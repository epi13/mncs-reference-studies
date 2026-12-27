# PNG comparison oracle

From mncs-media 6b1e688, with the wrong-magic length corrected and the
Title comment clarified. Compare Pillow center sampling and metadata
against the native Media application independently. With Pillow and
ffprobe installed, run from here in a disposable checkout.

    python3 scripts/run_backend_checks.py --fixtures generated --work work

The fixture generator and historical JSON CLI remain available through
tools/media_backend.py. Media does not import this study.
