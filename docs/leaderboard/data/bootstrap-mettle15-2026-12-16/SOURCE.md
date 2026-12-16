# Mettle 1.5 bootstrap reports

These reports give Mettle 1.5's test-set intervals on all 22 board columns.
They come from its runs on H100 GPUs made by Oskar Thaeter at the Technical
University of Munich, whose results are under `data/out/results/<dataset>/mettle15/`.

The reports are the unmodified output of
`scripts.paired_bootstrap.run_all_columns(models=["mettle15"])` at commit
`a461f85f` (clean checkout), with no `--allow-*` or `--skip-missing` option:
2,000 percentile-bootstrap replicates at seed 0, conditional on the fitted
heads. Each report has `reproduces_stored_values: true`: the stored
predictions give back the committed score without resampling.

`index.json` is the index `run_all_columns` wrote, with three fields added
to each column, as in the 2026-12-08 indexes: `report_sha256`,
`input_options` (all false) and `point_replay_status`. `SHA256SUMS` covers
every other file in this directory.

The MIHIC run used the metadata rows sorted by id (#4); the other models'
MIHIC results used the order of their own extraction.
