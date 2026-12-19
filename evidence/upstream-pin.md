# Upstream pin

The revision of upstream Rattle that every lesson and link in this lab refers to.

| Field                      | Value                                                                       |
| -------------------------- | --------------------------------------------------------------------------- |
| Repository                 | <https://github.com/anthropics/rattle>                                      |
| Revision                   | `3237c1496bb7566637d2bacf51c67d8c984d4e56`                                  |
| Commit date and subject    | 2026-12-17 10:59:25 -0800, "Initial release"                                |
| License                    | Apache License 2.0 (`LICENSE`); third-party notices listed in `NOTICE`      |
| Copyright                  | 2026 Anthropic PBC                                                          |
| Upstream status            | Research preview; not maintained; not accepting contributions; not audited  |
| Bazel version pinned       | 9.3.1 (`rattle/.bazelversion`)                                              |
| Rust toolchain for AnTT    | `nightly-2026-08-15` (`antt/rust-toolchain.toml`)                           |
| Target                     | x86-64 Linux only, no glibc                                                 |
| Reported bootstrap cost    | 4 to 6 hours on 12 cores with 32 GiB of memory (upstream's figure)          |
| Size of a shallow checkout | about 1 GiB, 59,151 files (measured here, see below)                        |

## How it was recorded

Recorded on 2026-12-19 by the Loop 001 session.

```sh
git ls-remote https://github.com/anthropics/rattle HEAD
# 3237c1496bb7566637d2bacf51c67d8c984d4e56  HEAD

git clone --depth 1 --filter=blob:limit=2m https://github.com/anthropics/rattle rattle
cd rattle
git rev-parse HEAD            # 3237c1496bb7566637d2bacf51c67d8c984d4e56
git log -1 --format='%ci %s'  # 2026-12-17 10:59:25 -0800 Initial release
du -sh .                      # 1007M
```

The clone was made outside this repository, read only, and nothing in it was executed.
This repository does not vendor or redistribute any upstream file.

## Files read for the lessons

- `README.md`, `NOTICE`, `LICENSE`
- `rattle/README.md` (building from source, bootstrapping)
- `rattle/docs/GUIDE.md`
- `rattle/docs/THREAT_MODEL.md`
- `antt/README.md` (features, trusted base)
- `rattle/tests/programs/hello/src/main.rt`, `rattle/tests/first_programs/README.md`
- Existence checked for every upstream path the labs link to.

## Updating the pin

A new pin is a decision for the owner. When it happens: record the new revision here with
the same commands, re-read the files above for changes, update every pinned link (search
the repository for the old hash), re-run the preflight, and note the change in
`CHANGELOG.md` and the loop report.
