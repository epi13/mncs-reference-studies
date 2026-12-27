# Independent library checks

Run each listed file with Python 3 from this directory. Each program recomputes reference values independently. Run the native tests in the source repository separately to check the implementation. The UI example also writes mncs-ui/target/board.html. These are experimental fixtures outside the numbered MRS protocol.

The FEM checker now counts executed expectations dynamically. The original printed a fixed total of 22.

- `mncs-control/tools/oracle_pid.py` from mncs-control at `909c553e2aa1625b766bb56281b8ad8f42b03fa6`
- `mncs-ui/tools/oracle_ui.py` from mncs-ui at `830e8df8b1834c4ce497b3c7fb253fab46e99b61`
- `mncs-physics/tools/oracle_physics.py` from mncs-physics at `1752e087e84c158d24fe112acd7fa698326d7876`
- `mncs-fluid/tools/oracle_fluid.py` from mncs-fluid at `a33e4ddebe78a1f2092c9be298c44df2ff3db0f8`
- `mncs-atomic/tools/oracle_atomic.py` from mncs-atomic at `1af0a3b26a4a5f4ceb8ae0da7cbc80fb852c2c61`
- `mncs-fem/tools/oracle_bar1d.py` from mncs-fem at `4dce25b970668e7d87cafbddbc60243a16658818`

The [Signal study](mncs-signal/README.md) compares three native backends against independently regenerated NumPy vectors.

The [Crypto reference](mncs-crypto/README.md) checks public known-answer fixtures and native experiment results.

The [Math reference](mncs-math/README.md) preserves the independent oracles and input tables for module and example corpora.

The [TUI comparison](mncs-tui/README.md) records Unix terminal behavior and the clipping and color fixtures.
