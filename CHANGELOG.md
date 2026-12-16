# Changelog

All notable changes to this project are documented in this file.

## [unreleased]

## [0.2.0] - 2026-12-16

### Added

- `mettle15`: Mettle 1.5 (`slideflow-labs/mettle-1.5`, Slideflow Labs), the released
  successor of the Mettle pre-release, with the pre-release's architecture and loading
  (own model file, client config, model facts, tests).
- Mettle 1.5's results on all 18 datasets and the HER2 scanner robustness
  evaluation (H100), with its test-set intervals on the 22 board columns
  (`docs/leaderboard/data/bootstrap-mettle15-2026-12-16/`).
- A reproducibility page (`docs/reproducibility.md`, under Guides): which tasks
  rerun exactly, where differences come from (the metadata row order, the GPU
  class, the dense tasks' CUDA kernels), and a checklist for comparing a rerun
  with a committed result.

### Changed

- TUM-HER2-TwoScans (`SchuefflerLab/tum-her2-twoscans`), the tile set of the
  GT450 and AT2 columns, is public on the Hugging Face Hub with gated access,
  granted automatically once the access form is submitted. Its pin moves to the
  release commit `ab561ef`, which holds the same data files as the previous pin
  `033b494`. The Datasets page gives its citation, licence terms and access.
- The HER2 robustness table and the interval export read every bootstrap report
  directory, `docs/leaderboard/data/bootstrap-*/`, so a new model's directory needs
  no edit to code, docs or tests. A model with two different reports is refused. The
  2026-12-08 ADEL/HER2Match `SOURCE.md` is back to its original text.

### Removed

- `mettle`, the Mettle pre-release (`slideflow-labs/mettle-1`, formerly
  `slideflow-labs/Mettle`): Mettle 1.5 (`mettle15`) replaces it, so the board keeps
  one version of the model. Its committed results stay under `data/out/results/` and
  in v0.1.0; re-registering it would bring them back without a rerun.

### Fixed

- MIHIC's metadata generator writes the rows sorted by id, so two extractions of
  the same Zenodo archive give the same file, and training with the same seed
  draws the same batches. Metadata already written is not regenerated.
- `setup_repo models` and `setup_repo all` exit 1 when a model's weights fail to
  cache (a Hub error or the network), so a script does not go on without them.
  Access states (`no_token`, `gated_denied`, `not_found`) are still reported
  without failing setup.
- Code checks no longer fail at checkout on pull requests from forks.

## [0.1.0] - 2026-12-15

First public release, accompanying the Sepia preprint
([arXiv:2612.16520](https://arxiv.org/abs/2612.16520)): the benchmark code,
dataset loaders and splits, the committed results and the leaderboard.

[0.2.0]: https://github.com/wearewaiv/sepia/releases/tag/v0.2.0
[0.1.0]: https://github.com/wearewaiv/sepia/releases/tag/v0.1.0
