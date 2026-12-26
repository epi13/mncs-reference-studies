# Frozen Stage-0 reference

This is a source archive for independent comparison and recovery. It is
outside the numbered reimplementation studies. No new conformance claim is
made. The native Gen 9 seed and compiler rebuild do not require this archive.

| Snapshot | Source | Revision | Included paths |
|---|---|---|---|
| language.tar.gz | https://github.com/epi13/mncs-language | 6a3f6907e4acd4a98afd4a9421548a978ff266e6 | Cargo manifests and lock, crates, library, LICENSE under .bootstrap |
| compiler.tar.gz | https://github.com/epi13/mncs-compiler | abb4d99d849cb2f6c2c0db7d001ff9dc89435437 | Language lock, Stage-0 probe, artifact codec, VM emitter adapter, LICENSE |

Both snapshots were made from Git objects with git archive and gzip -n.
They contain the original license files. The study checkout carries no
compiled binaries, credentials or Cargo caches. This is the development
probe source at the listed revision. Historical qualification receipts
identify their own earlier probes. Preserve those identities.

## Reproduce the offline build check

Run here with the pinned Rust dependencies already available locally.

```sh
set -eu
sha256sum -c SHA256SUMS
d=$(mktemp -d)
tar -xzf language.tar.gz -C "$d"
tar -xzf compiler.tar.gz -C "$d"
cd "$d"
echo 6a3f6907e4acd4a98afd4a9421548a978ff266e6 > .bootstrap/revision
cargo check --offline --locked --manifest-path tools/stage0-probe/Cargo.toml
```

The extraction and offline check passed. The archives cover the probe build,
not the complete upstream example and testing trees. Use the pinned upstream
revisions for historical studies requiring those trees. Source archives are
not substitutes for a sealed compiler or its custody record.

## Final language workspace before removal

[language-f06513c.tar.gz](language-f06513c.tar.gz) preserves the entire tracked
tree of [mncs-language at f06513c](https://github.com/epi13/mncs-language/tree/f06513c35583ab74258b360ca4a903d9b487f14f),
including the Apache-2.0 license, all eight crates, lockfile, tools, CI,
specifications and fixtures. This separate snapshot leaves the older probe
pair above intact. It records the Rust implementation for recovery and
comparison. Follow [mncs-compiler](https://github.com/epi13/mncs-compiler)
for current development.

Reproduce from the language Git repository with
`git archive f06513c35583ab74258b360ca4a903d9b487f14f | gzip -n > language-f06513c.tar.gz`.
To restore from this directory with dependencies cached, run

```sh
set -eu
sha256sum -c SHA256SUMS
dest=$(mktemp -d)
tar -xzf language-f06513c.tar.gz -C "$dest"
cd "$dest"
cargo metadata --locked --offline --no-deps --format-version 1
```

Some integration tests also require sibling repositories such as mncs-stdlib.
