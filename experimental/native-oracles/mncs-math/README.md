# Math fixture provenance

The independent oracle calculations, hand-authored tables and example checks come from [mncs-math at f4b034f](https://github.com/epi13/mncs-math/tree/f4b034fe9571aba3126b05c0776fe74eb4f226b7) under the included license. This is a fixture reference, outside the numbered MRS protocol.

Run `python3 tools/mkcorpus.py` and `python3 tools/gen_examples.py` here with Python 3. The encoders now label returns and expected failures explicitly in schema 0.2. Requests retain schema 0.1. Compare both generated corpus directories with the corresponding Math directories before accepting fixture changes. The first command encodes frozen tables without recomputing the underlying mathematics. Review table changes against the matching oracle or an independent derivation.
