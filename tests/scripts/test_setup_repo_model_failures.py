"""`setup_repo models` and `setup_repo all` exit 1 when weights fail to cache."""

from scripts.setup.datasets import DownloadResult
from scripts.setup.models import AccessResult
from scripts.setup.smoke_test import SmokeTestResult


class TestModelFailuresExitNonzero:
    """A Hub error or a failed download leaves weights uncached, and the
    offline compute nodes then fail on them: `models` and `all` exit 1.
    Access states (no token, gate not accepted, repository not found) are
    reported without failing, as before.
    """

    @staticmethod
    def _invoke(monkeypatch, statuses, *args):
        from typer.testing import CliRunner

        from scripts import setup_repo

        monkeypatch.setattr(
            setup_repo,
            "run_models",
            lambda only=None: [
                AccessResult(f"model_{i}", "x", status, "detail")
                for i, status in enumerate(statuses)
            ],
        )
        return CliRunner().invoke(setup_repo.app, list(args))

    def test_models_exits_1_on_a_hub_error(self, monkeypatch):
        result = self._invoke(monkeypatch, ["accessible", "error"], "models")
        assert result.exit_code == 1
        assert "model_1" in result.output

    def test_models_exits_1_on_a_failed_download(self, monkeypatch):
        result = self._invoke(
            monkeypatch, ["weights_download_failed"], "models"
        )
        assert result.exit_code == 1

    def test_models_exits_0_on_access_states(self, monkeypatch):
        result = self._invoke(
            monkeypatch,
            ["accessible", "no_token", "gated_denied", "not_found"],
            "models",
        )
        assert result.exit_code == 0, result.output

    def test_all_reports_a_model_failure_in_its_exit(self, monkeypatch):
        from scripts import setup_repo

        monkeypatch.setattr(setup_repo, "run_env", lambda root: True)
        monkeypatch.setattr(
            setup_repo,
            "run_datasets",
            lambda root, max_workers=None: [
                DownloadResult("mihic", "skipped_existing")
            ],
        )
        monkeypatch.setattr(setup_repo, "run_configs", lambda root, device: 0)
        monkeypatch.setattr(
            setup_repo,
            "run_smoke",
            lambda root, dataset="mihic": SmokeTestResult(
                dataset, "tiny_backbone", True, "ok"
            ),
        )
        result = self._invoke(monkeypatch, ["error"], "all")
        assert result.exit_code == 1
        assert "model model_0" in result.output
