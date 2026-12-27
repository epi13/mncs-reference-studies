# Signal numerical reference

The independent NumPy generator and its tests came from
`epi13/mncs-signal` at `3ac0155f9cac98da5aa4e33a4a7d569e6cb47230`.
This experimental reference uses the original license. It does not
execute the DSP implementation.

Install `requirements-ci.txt` in an isolated environment. To reproduce
the frozen inputs, run `python build_signal_corpora.py --verify --directory PATH`
with the Signal corpus directory. Omit `--verify` only to generate new
vectors into a separate directory for review.

For an independent comparison, run the Signal manifest commands first.
Set `SIGNAL_ROOT` to that checkout and run `python -m pytest -qs signal_oracle_checks.py`
here. The study compares each backend's returned values with the same
freshly generated expectations, including raw floating-point bits. It
also checks the full case inventory, suite summaries and CI dependency
declarations. A missing result fails. UNKNOWN compiler obligations remain
visible even when numerical observations agree.
