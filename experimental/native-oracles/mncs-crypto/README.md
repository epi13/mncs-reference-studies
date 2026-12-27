# Public known-answer reference

Derived from [mncs-crypto at be41d3a](https://github.com/epi13/mncs-crypto/tree/be41d3a30d61624eafc537122f6655a3d4baeb77/scripts).
The fixtures are published examples from FIPS 180-4 and RFCs 4231,
5869 and 8032. This study tests functional agreement only. It provides
no timing or security assurance.

With Python 3 and the cryptography package installed, run
`python3 verify.py /path/to/mncs-crypto` to recompute the independent
checks and compare the frozen inputs, including the restricted HKDF
subset. Add `--reports` after running all native experiments to require
the exact cases and returned values on every applicable backend.
UNKNOWN reports retain their unresolved reasons.

For intentional vector updates, run `python3 build_crypto_corpora.py DIR`
into a scratch directory. Review the full corpus and regenerate the
Cranelift subset from its backend allowlist before updating native pins.
The byte literal helper converts published hex into MNCS fixture syntax.
