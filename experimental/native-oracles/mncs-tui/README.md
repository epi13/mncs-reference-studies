# Unix terminal comparison

Frozen from [mncs-tui 5f5f363](https://github.com/epi13/mncs-tui/tree/5f5f3636978819239b4b8920021e540b34e5e143) under the included license. This comparison is outside the numbered MRS protocol. Run `cargo test --locked --workspace` here to reproduce the rectangular clipping and cyan SGR expectations. The Rust reference also records Unix acquisition, polling, resize and cleanup behavior. The two unit tests do not exercise a real TTY.

For a 3 by 2 blank frame, writing abcd at zero-based (2,1) leaves six cells and a single a in the bottom-right corner. Bold cyan emits ESC followed by `[0;1;36m` on first use and no bytes on repetition. The Rust indexed and RGB branches concatenate 8 to 30 or 40, producing invalid 308/408 prefixes. Use the standard 38/48 prefixes in native projections.
