# Evidence

Recorded outputs that back the lab's claims. A result is **measured** only if it is here (or in a loop report) with its command and the upstream revision. See the [methodology](../docs/methodology.md).

| File | What it records | Command | Date |
| ---- | --------------- | ------- | ---- |
| [upstream-pin.md](upstream-pin.md) | Pinned upstream revision, license, toolchain pins | `git ls-remote`, shallow `git clone` | 2026-12-19 |
| [preflight/2026-12-19-maintainer-host.txt](preflight/2026-12-19-maintainer-host.txt) | Host preflight, text | `bash scripts/preflight.sh --out …` | 2026-12-19 |
| [preflight/2026-12-19-maintainer-host.json](preflight/2026-12-19-maintainer-host.json) | Same run, JSON | `bash scripts/preflight.sh --json --out …` | 2026-12-19 |

The maintainer host is a Windows workstation running Ubuntu 24.04 under WSL2, x86-64. Verdict: `not_ready` (memory 15.5 GiB below upstream's 32 GiB; rustup missing).

## Adding evidence

- Name files `YYYY-MM-DD-short-description.ext`.
- Include the command, the upstream revision and the date.
- Strip anything private: user names, home paths, host names, tokens.
- Never edit a recorded output. Re-run and add a new file instead.
