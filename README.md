<p align="center">
  <img src="docs/assets/banner.svg" alt="Rattle Lab: learn verified systems programming, one honest experiment at a time" width="100%">
</p>

<p align="center">
  <a href="https://sonixz.github.io/rattle-lab/">Website</a> ·
  <a href="#the-learning-path">Learning path</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#where-things-stand">Status</a> ·
  <a href="docs/concepts.md">Concepts</a> ·
  <a href="docs/glossary.md">Glossary</a> ·
  <a href="docs/methodology.md">Methodology</a> ·
  <a href="docs/sources.md">Sources</a> ·
  <a href="devlog/index.html">Devlog</a>
</p>

# Rattle Lab

**An independent, open educational lab for learning Rattle and AnTT — verified systems programming — through ten progressive labs, with every result honestly labelled.**

[Rattle](https://github.com/anthropics/rattle) is an experimental, Rust-like language in which programs carry machine-checked proofs, down to the executable. Its contracts and proofs are written in **AnTT**, a proof assistant. Both are research previews. Rattle Lab turns them into a learning path: what the ideas mean, how to read a contract, how to tell whether your machine can even build the toolchain, and how to check claims instead of repeating them.

> [!IMPORTANT]
> **Independent project.** Rattle Lab is not affiliated with, endorsed by or maintained by Anthropic or the Rattle authors. Upstream Rattle and AnTT are Copyright 2026 Anthropic PBC, under the Apache License 2.0, and are described upstream as research previews that are **not security audited** and must not be used to verify untrusted or malicious code. This lab teaches; it gives **no security assurance**.

## Contents

- [Why this lab](#why-this-lab)
- [The learning path](#the-learning-path)
- [Quick start](#quick-start)
- [Prerequisites](#prerequisites)
- [Where things stand](#where-things-stand)
- [How a Rattle program is checked](#how-a-rattle-program-is-checked)
- [Methodology: evidence first](#methodology-evidence-first)
- [Repository map](#repository-map)
- [Develop and test this repository](#develop-and-test-this-repository)
- [The website](#the-website)
- [Contributing, security, license](#contributing-security-license)

## Why this lab

| You want to…                                 | Start here                                                                                    |
| -------------------------------------------- | --------------------------------------------------------------------------------------------- |
| Understand the ideas without installing      | [Concepts](docs/concepts.md), then [Lab 03 · Contracts](labs/03-contracts/README.md)          |
| Know if your machine can build the toolchain | [Lab 00 · Toolchain & preflight](labs/00-toolchain/README.md) and `bash scripts/preflight.sh` |
| Check what has really been run here          | [Evidence](evidence/README.md) and [STATUS.md](STATUS.md)                                     |
| Run one rule in Python, Rust and a proof     | [EP02 experiment](experiments/ep02-file-authz/README.md)                                      |
| Learn how the lab decides what to claim      | [Methodology](docs/methodology.md) and [Sources](docs/sources.md)                             |
| See how the work was done, loop by loop      | [Devlog](devlog/index.html) and [loops/](loops/)                                              |

Three ideas run through every lab:

1. **Proofs instead of runtime checks.** In Rattle, `a + b` or `v[i]` is not checked while the program runs; the compiler asks for a proof that it cannot overflow or go out of bounds.
2. **A guarantee is only as good as its trusted base.** Upstream lists what is trusted: the AnTT kernel, the front end, the machine model, the build. Each lab says which part of that base it relies on.
3. **Evidence or it did not happen.** A lab is _measured_ only when its command and output are recorded. Until then it says _outlined_ or `not_run`.

## The learning path

Ten labs, each building on the one before. Every lab README has objectives, the key ideas, a worked explanation, exercises, a "what verified would mean" section, upstream pointers pinned to one revision, and a status.

```mermaid
---
title: Learning path, labs 00 to 09
---
flowchart LR
  L00["00 Toolchain and preflight"] --> L01["01 Hello"]
  L01 --> L02["02 Types and ownership"]
  L02 --> L03["03 Contracts"]
  L03 --> L04["04 Proofs"]
  L04 --> L05["05 Counter invariants"]
  L05 --> L06["06 State machine"]
  L05 --> L07["07 Access control"]
  L03 --> L08["08 Rust comparison"]
  L04 --> L09["09 Agent experiment"]
  classDef measured fill:#d5f1ec,stroke:#0d6b63,color:#142033
  classDef outlined fill:#e3e7f7,stroke:#3f4f8a,color:#142033
  class L00 measured
  class L01,L02,L03,L04,L05,L06,L07,L08,L09 outlined
```

_Scope: the curriculum as of Loop 001. Last reviewed: 2026-12-19._ Teal is measured (lab 00's preflight ran and is recorded); blue is outlined (written, not executed here). Labs 06 and 07 both build on invariants; lab 08 only needs contracts; lab 09 needs proofs. The diagram leaves out the per-lab statuses of individual checks, which each lab README lists.

| #   | Lab                                                                   | You will learn                                                        | Status                                       |
| --- | --------------------------------------------------------------------- | --------------------------------------------------------------------- | -------------------------------------------- |
| 00  | [Toolchain & preflight](labs/00-toolchain/README.md)                  | What is upstream, how the bootstrap works, whether your host is ready | preflight **measured** · bootstrap `not_run` |
| 01  | [Hello, Rattle](labs/01-hello/README.md)                              | Crate layout, the Rust dialect, what a verdict promises               | **outlined** · build `not_run`               |
| 02  | [Types, ownership & memory safety](labs/02-types-ownership/README.md) | Linear, Drop and Copy types; borrows; aborting panics                 | **outlined** · build `not_run`               |
| 03  | [Contracts](labs/03-contracts/README.md)                              | `requires`, `ensures`, `#[total]`; why operators need proofs          | **outlined** · build `not_run`               |
| 04  | [Proofs](labs/04-proofs/README.md)                                    | Goals as records, tactics, holes, invariants, axioms                  | **outlined** · checker `not_run`             |
| 05  | [A counter and its invariants](labs/05-counter-invariants/README.md)  | Ghost fields, models, facts that always hold                          | **outlined** · checker `not_run`             |
| 06  | [A verified state machine](labs/06-state-machine/README.md)           | Transition specs, linear states                                       | **outlined** · checker `not_run`             |
| 07  | [Access control](labs/07-access-control/README.md)                    | Policies as specifications; reviewing contracts                       | **outlined** · checker `not_run`             |
| 08  | [Rust, side by side](labs/08-rust-comparison/README.md)               | Runtime checks versus proof obligations; fair comparisons             | **outlined** · comparison `not_run`          |
| 09  | [An agent experiment](labs/09-agent-experiment/README.md)             | AI-written proofs with the checker as judge; pre-registration         | **outlined** · experiment `not_run`          |

The full index with prerequisites per lab is in [labs/README.md](labs/README.md).

## Quick start

You can read every lab without installing anything. To run this repository's own checks and preview the website:

```sh
git clone https://github.com/sonixz/rattle-lab.git
cd rattle-lab

# 1. Is this host able to build the Rattle toolchain? Read-only, takes a second.
bash scripts/preflight.sh

# 2. Preview the website locally (needs Node.js 22 or later).
npm ci
npm run serve          # then open http://127.0.0.1:4173/
```

Compare your preflight output with the [recorded result](evidence/preflight/2026-12-19-maintainer-host.txt). Then start with [Lab 00](labs/00-toolchain/README.md).

## Prerequisites

| To…                                | You need                                                                                                          | Notes                                                              |
| ---------------------------------- | ----------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Read the labs                      | A browser                                                                                                         | Everything is text, diagrams and exercises.                        |
| Run the preflight                  | Bash 4.4+, GNU coreutils, Linux                                                                                   | Read-only. Installs and downloads nothing.                         |
| Develop this repository            | Node.js 22+ (24 recommended, see `.nvmrc`), npm, Git                                                              | Dev tools only; the site itself has no runtime dependency.         |
| Run the browser tests              | Chromium from Playwright: `npx playwright install chromium`                                                       | About 130 MiB download.                                            |
| Build Rattle itself (labs 01 → 09) | x86-64 Linux, rustup, network, Bash 4.4+, coreutils 8.31+, and per upstream **about 32 GiB RAM, 12 cores, 4–6 h** | Not done in this lab yet. Run the preflight and read Lab 00 first. |

The Rattle requirements are upstream's figures at the [pinned revision](evidence/upstream-pin.md), not this lab's measurements.

## Where things stand

As of **Loop 002, 2026-12-19**. The full verified state is in [STATUS.md](STATUS.md).

| Item                                   | Status             | Evidence                                                                                                        |
| -------------------------------------- | ------------------ | --------------------------------------------------------------------------------------------------------------- |
| Upstream revision pinned (`3237c14`)   | measured           | [evidence/upstream-pin.md](evidence/upstream-pin.md)                                                            |
| Upstream license read (Apache-2.0)     | measured           | same file                                                                                                       |
| Preflight on the maintainer host       | measured           | [verdict `not_ready`](evidence/preflight/2026-12-19-maintainer-host.txt): 15.5 GiB RAM < 32 GiB, rustup missing |
| Rattle toolchain bootstrap             | `not_run`          | Host below upstream's memory figure; needs a bigger host and approval                                           |
| Any Rattle program compiled or checked | `not_run`          | No toolchain yet                                                                                                |
| Proofs verified by this lab            | **none**           | None is claimed                                                                                                 |
| Website                                | live, checked live | <https://sonixz.github.io/rattle-lab/>; [live check](evidence/live/2026-12-19-live-check.md)                    |
| Ways to build the toolchain            | researched         | [docs/build-options.md](docs/build-options.md): nothing provisioned; paid options need owner approval           |

## How a Rattle program is checked

```mermaid
---
title: From source to a checked executable, with the trusted parts marked
---
flowchart LR
  src["Source .rt with contracts"] --> fe["Front end (trusted)"]
  fe --> mir["MIR with formal semantics"]
  mir --> obl["Proof obligations"]
  proofs["Your proofs in AnTT"] --> antt["AnTT checker (trusted kernel)"]
  obl --> antt
  mir --> be["Verified backends"]
  be --> bin["x86-64 Linux executable"]
  bin --> model["x86 and Linux models (trusted, tested not proved)"]
  classDef trusted fill:#fff1c9,stroke:#8a4b00,color:#142033
  classDef checked fill:#d5f1ec,stroke:#0d6b63,color:#142033
  class fe,antt,model trusted
  class be checked
```

_Scope: one crate, simplified from upstream's README and threat model at the pinned revision. Last reviewed: 2026-12-19._ Amber parts are trusted: no proof covers them. The front end matters most for a reader: proofs are about MIR, so a bug in lowering source to MIR means the wrong program is verified. The diagram leaves out Bazel, caches, the bootstrap and the `rattle` executable itself, which upstream also lists as trusted; see [docs/concepts.md](docs/concepts.md#the-trusted-base).

## Methodology: evidence first

```mermaid
---
title: How a lab claim earns its status
---
stateDiagram-v2
  [*] --> planned
  planned --> outlined: lesson written
  outlined --> not_run: tried, could not run
  not_run --> outlined: blocker removed
  outlined --> measured: command ran, output recorded
  measured --> measured: re-run on a new pin
```

_Scope: the status of any lab or check. Last reviewed: 2026-12-19._ A claim only reaches **measured** with a command, its output and the upstream revision, stored in [`evidence/`](evidence/). A proof is called **verified** only when its checker ran and accepted it; no such claim exists yet. `blocked` (not drawn) marks work that needs a resource or an approval first. Details in [docs/methodology.md](docs/methodology.md).

## Repository map

```text
rattle-lab/
├── README.md            you are here
├── labs/                ten labs, one README each (00 → 09) and an index
├── docs/                concepts, glossary, setup, methodology, sources, roadmap, build options,
│                        integration rules, Pages runbook, ADRs
├── evidence/            recorded outputs: upstream pin, preflight results, live site checks
├── scripts/             preflight.sh, site build, local server, link and diagram checks
├── public/              the static website (HTML, CSS, a little JS)
├── tests/               unit tests (node:test) and browser tests (Playwright + axe)
├── devlog/              one HTML page per loop, for humans
├── loops/               mission and machine-checked report of each loop
├── studio/              parallel work areas (design, editorial, media), merged when ready
└── PRODUCT · ARCHITECTURE · INFRASTRUCTURE · DECISIONS · STATUS · BACKLOG · VISION
```

## Develop and test this repository

```sh
npm ci                     # install dev tools (exact versions from package-lock.json)
npx playwright install chromium

npm run format:check       # Prettier
npm run lint               # html-validate, markdownlint, Mermaid checks
npm run typecheck          # TypeScript strict checkJs over all scripts and site JS
npm test                   # unit tests, including a real run of the preflight
npm run test:links         # every local link and anchor in the site and the Markdown
npm run test:e2e           # Chromium desktop + mobile: smoke flow, keyboard, axe, no overflow
npm run check              # all of the above, in the same order as CI

# the live site
npm run build && node scripts/check-live.mjs https://sonixz.github.io/rattle-lab/
PLAYWRIGHT_BASE_URL=https://sonixz.github.io/rattle-lab/ npx playwright test
```

`npm run preflight` runs the host check; `npm run serve` builds `_site/` and serves it on `127.0.0.1:4173`. The full guide, including how to reproduce the recorded evidence, is in [docs/setup.md](docs/setup.md).

## The website

The site in [`public/`](public/) is plain HTML and CSS with a small, optional script for search. It makes no external requests, sets no cookies and has no backend. It is **live at <https://sonixz.github.io/rattle-lab/>** and redeploys from `main` on every push, after the checks (Loop 002). Since Loop 003 the landing page is deliberately short: one question, three entry points (Experiments, Watch, Learn), why the lab exists, and what is proven versus not yet. Everything else is one click deeper, and the full text stays in this repository. See the [Pages runbook](docs/pages-runbook.md), [INFRASTRUCTURE.md](INFRASTRUCTURE.md) and, for parallel contributors, [the integration rules](docs/integration.md).

## Contributing, security, license

- **Contribute:** read [CONTRIBUTING.md](CONTRIBUTING.md). Conventional Commits, evidence for every claim, no fabricated results.
- **Security:** read [SECURITY.md](SECURITY.md). Never post secrets or private paths in issues; this lab gives no security assurance for Rattle.
- **How work is organised:** [LOOP.md](LOOP.md), the [devlog](devlog/index.html) and [DECISIONS.md](DECISIONS.md).
- **License:** original content of this repository is under the [Apache License 2.0](LICENSE). Upstream Rattle and AnTT are not redistributed here; short quotations from upstream documentation are attributed and remain under upstream's license and copyright. See [NOTICE](NOTICE).
