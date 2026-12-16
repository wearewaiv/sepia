# Reproducibility

A rerun from the same commit, the same data and the same weights does not
always give the same numbers to the last digit. This page says what a rerun
reproduces exactly, where the differences come from, and how to tell them
apart in a result file ([result files](results_format.md)).

## What a rerun reproduces exactly

The tasks that train a head on cached features rerun exactly on a GPU of the
same class: tile classification and regression, WSI classification and
regression (MIL), and survival. The runner seeds Python, NumPy and torch and
turns on cuDNN's deterministic convolutions (`Runner._seed_everything` in
`sepia/runner.py`). A full rerun of one board model, from a fresh download
and with every feature re-extracted, reproduced every metric of these tasks,
on the same GPU class and with the metadata rows in the same order.

## Where the differences come from

### The order of the metadata rows

The feature cache identifies a cohort by its sorted sample ids, so a cache
stays valid when the metadata lists the same samples in another order.
Training depends on the order: the seed fixes a permutation of row
positions, so the same seed draws other batches when the rows move.

MIHIC's metadata is written on your machine from the extracted Zenodo
archive (`leaderboard/datasets/mihic/generate_mihic.py`). It listed the tiles
in the order the file system returns them, which differs between two
extractions of the same archive. The generator now sorts the rows by id, as
HER2-IHC-40x's already did. The other cohorts ship their metadata with their
Hub mirror. Results committed before this change were trained on the row
order of their own extraction, which a new download does not restore: a
MIHIC rerun differs from them by a small amount.

A run records `provenance.dataset_metadata_sha256`, a hash of the metadata
file's bytes, so the hash changes with the row order. Two runs with
different hashes may hold the same samples in another order: compare the
sorted rows before reading a difference into it.

### The GPU class

A100, H100 and GH200 GPUs select different kernels for the same operation,
and these round differently. The deterministic settings make a run
repeatable on one GPU class, not across classes, and the rounding differences
add up over training. A committed result names its GPU class in `gpu_class`.
A run output names the GPU in `provenance.runtime.gpu`. Compare a rerun with
a result from the same class.

### Dense tasks on a GPU

Segmentation, instance segmentation and point detection are not
bit-reproducible on a GPU, even on one class. Two operations on their loss
path, the backward pass of bilinear `F.interpolate` and `nn.CrossEntropyLoss`
on (B, C, H, W) maps, have no deterministic CUDA implementation. Their
results depend on the order in which parallel threads add up partial sums,
which changes from run to run. `torch.use_deterministic_algorithms` stays
off for that reason: `RunnerConfig.strict_determinism` turns it on, and these
runs then raise an error at their first backward pass. Expect a rerun of a
dense task to differ by up to about the spread across seeds
(`<m>_seed_std`). On a CPU, a seed reproduces a run exactly.

## Differences that change no number

- **The model's revision.** A run records the Hub revision of the weights it
  loaded (`provenance.config.model_identity.revision`). A repository's `main`
  moves with every commit, including a README edit. A rerun can therefore
  record another revision of the same weights. Compare the weight files'
  SHA-256 at both revisions
  (`HfApi().model_info(repo_id, revision=..., files_metadata=True)`).
- **The pipeline fingerprint.** The feature cache's fingerprint includes a
  digest of the extraction code ([the feature cache](running.md#the-feature-cache)).
  A change to that code which leaves its output unchanged, such as a
  refactor or a moved module, still changes the fingerprint and forces a new
  extraction. A new fingerprint alone does not mean new features.

## Comparing a rerun with a committed result

1. Compare the same pair, with the same external tests. A run restricted
   with `--external-test` lacks the others.
2. Compare the weight files' hashes, not the revisions.
3. Compare `dataset_metadata_sha256`. If the hashes differ, compare the
   sorted rows.
4. Compare `gpu_class` with the GPU your run used.
5. For a dense task, measure the difference against the committed
   `<m>_seed_std`.
