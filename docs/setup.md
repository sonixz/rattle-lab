# Setup and reproducibility

How to run everything in this repository, and how to reproduce each recorded piece of evidence. Commands are tested on Ubuntu 24.04 (x86-64) with Node.js 24; anything else is marked.

## Contents

- [1. Read without installing](#1-read-without-installing)
- [2. Run the preflight](#2-run-the-preflight)
- [3. Develop this repository](#3-develop-this-repository)
- [4. Reproduce the recorded evidence](#4-reproduce-the-recorded-evidence)
- [5. Building Rattle itself](#5-building-rattle-itself)
- [Troubleshooting](#troubleshooting)

## 1. Read without installing

Every lab is a Markdown file under [`labs/`](../labs/README.md). The website in `public/` opens directly from disk too (`public/index.html`), though search and the mobile menu work best through the local server below.

## 2. Run the preflight

```sh
git clone https://github.com/sonixz/rattle-lab.git
cd rattle-lab
bash scripts/preflight.sh            # human-readable table and verdict
bash scripts/preflight.sh --json     # same, as JSON (schema rattle-lab.preflight/1)
bash scripts/preflight.sh --json --out my-host.json
```

What it does: reads `uname`, `/proc/cpuinfo`, `/proc/meminfo`, `df` for the current directory, the Bash and coreutils versions, and whether `git`, `rustup` and `bazel` are on your `PATH`. What it never does: install, download, build, or write anything except the `--out` file. It always exits 0 when it ran; the verdict is in the output.

| Check           | Threshold                      | Source of the threshold                  |
| --------------- | ------------------------------ | ---------------------------------------- |
| `platform`      | Linux x86_64                   | upstream: only x86-64 Linux is supported |
| `cpu_x86_64_v3` | AVX2, BMI2, FMA present (warn) | upstream threat model assumes x86-64-v3  |
| `cpu_cores`     | 12 or more (warn)              | upstream's reference build machine       |
| `memory`        | 32 GiB or more (fail)          | upstream's reference build machine       |
| `disk_free`     | 20 GiB or more (warn)          | **this lab's estimate**, not upstream's  |
| `bash`          | 4.4 or later (fail)            | upstream build instructions              |
| `coreutils`     | GNU, 8.31 or later (fail)      | upstream build instructions              |
| `git`           | present (fail)                 | needed to fetch the pinned revision      |
| `rustup`        | present (fail)                 | upstream build instructions              |
| `bazel`         | present (warn only)            | upstream pins Bazel 9.3.1                |

Output contains hardware facts and tool versions. It contains no user name and no path; check before you share it anyway.

## 3. Develop this repository

Requirements: Node.js 22 or later (24 recommended; `.nvmrc` says 24), npm, Git, and for browser tests a Playwright Chromium.

```sh
nvm use                         # optional, picks Node 24 from .nvmrc
npm ci                          # exact dev-tool versions from package-lock.json
npx playwright install chromium # about 130 MiB, once

npm run serve                   # build _site/ and serve it on http://127.0.0.1:4173/
npm run check                   # every check, in the same order as CI
```

| Command                | What it runs                                                                         |
| ---------------------- | ------------------------------------------------------------------------------------ |
| `npm run build`        | `scripts/build-site.mjs`: copies `public/` to `_site/`, `devlog/` to `_site/devlog/` |
| `npm run format`       | Prettier, writing                                                                    |
| `npm run format:check` | Prettier, checking only                                                              |
| `npm run lint`         | html-validate on site and devlog, markdownlint on all Markdown, Mermaid checks       |
| `npm run typecheck`    | `tsc` in strict `checkJs` mode over scripts, site JS and tests                       |
| `npm test`             | unit tests with `node:test`, including a real run of the preflight                   |
| `npm run test:links`   | every local link and anchor in `_site/` and in the repository's Markdown             |
| `npm run test:e2e`     | Playwright, Chromium desktop and Pixel 7 profiles, axe accessibility checks          |
| `npm run preflight`    | the host check                                                                       |

External links are not fetched by default. `node scripts/check-links.mjs --external` fetches them, after `npm run build`.

No environment variable is needed; see [`.env.example`](../.env.example).

## 4. Reproduce the recorded evidence

| Evidence                                                                           | Reproduce with                                                                               |
| ---------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| [Upstream pin](../evidence/upstream-pin.md)                                        | the `git ls-remote` and `git clone --depth 1` commands in that file, outside this repo       |
| [Preflight, maintainer host](../evidence/preflight/2026-12-19-maintainer-host.txt) | `bash scripts/preflight.sh` on your host; compare check by check                             |
| Test results of each loop                                                          | `npm run check`; compare with `tests` in [`loops/001-report.json`](../loops/001-report.json) |

Your preflight will differ where your hardware differs. That is the point: it tells you which requirement your machine misses.

## 5. Building Rattle itself

Not done in this lab yet. Upstream's instructions (pinned revision, `rattle/README.md`) say bootstrapping takes four to six hours on 12 cores with 32 GiB of memory and needs rustup, network access, Bash 4.4+, coreutils 8.31+ and the x86 model. Before starting:

1. Run the preflight and get a `ready` verdict.
2. Agree the time and machine with the project owner: it is a multi-hour job.
3. Clone upstream **outside** this repository, at the pinned revision.
4. Do not share AnTT or Bazel caches with people or jobs you do not trust (upstream's advice).
5. Record the exact commands, start and end times and output in `evidence/` as a new loop.

[Lab 00](../labs/00-toolchain/README.md) explains each stage of the bootstrap.

## Troubleshooting

- **`fs.globSync is not a function`** when linting: your Node.js is older than 22. Use Node 24 (`nvm use`).
- **Playwright says the browser executable does not exist:** run `npx playwright install chromium`.
- **Port 4173 in use:** `node scripts/serve.mjs 5000`. The browser tests expect 4173.
- **Preflight `coreutils` fails on macOS:** BSD tools are not GNU coreutils; upstream does not support macOS hosts.
