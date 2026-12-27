# Numerics reference values and lowering exhibits

Source [mncs-numerics](https://github.com/epi13/mncs-numerics/tree/516d6236fceb2b99c8668a61aee72713438ee8f4)
at 516d6236fceb2b99c8668a61aee72713438ee8f4. The generator writes to
scratch and its helper retains only value and corpus encoding. No
execution results enter the oracle. Run here with Python 3 and assertions
enabled, then compare against the independent checkout.

    python3 scripts/gen_corpora.py
    diff -ru target/corpora /path/to/mncs-numerics/tests/corpora

All 15 corpora must match byte for byte, including float bit patterns and
expected traps. Residual and closed-form checks run during generation.
The P-014 C11 and LLVM files document historical compiler lowering
of the four-lane dot product. Only trailing blank lines were removed.
