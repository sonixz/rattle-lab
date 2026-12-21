# ARCHITECTURE · Rattle Lab

> How the repository and the site are built, and why. Read this before changing structure. Last reviewed: 2026-12-19 · Loop: loop-001

## System context

```mermaid
---
title: System context — Rattle Lab
---
flowchart LR
  reader(["Reader: browser or GitHub"])
  maint(["Maintainer or agent"])
  subgraph lab["Rattle Lab repository (public)"]
    docs["Labs and docs, Markdown"]
    site["Static site, public/"]
    pre["Preflight script"]
    ev["Evidence files"]
  end
  gh[("GitHub: repo, Actions, Pages later")]
  up[("Upstream Rattle at pinned revision")]
  host[("Reader's own Linux host")]
  reader -->|"reads"| docs
  reader -->|"HTTPS, static files only"| site
  reader -->|"runs, read-only"| pre
  pre -->|"reads /proc, versions"| host
  maint -->|"git push, CI"| gh
  docs -->|"links, never copies"| up
  site -->|"links"| up
  pre -.->|"thresholds quoted from"| up
  ev -.->|"outputs of"| pre
```

_Scope: everything this repository touches. Last reviewed: 2026-12-19._ There is no server, database, account or secret: the trust boundary is the reader's own machine when they run the preflight, which reads system facts and writes nothing. Upstream is only linked at a pinned revision, never fetched by the site or the scripts. GitHub Pages is shown as "later" because it is not activated ([ADR 0002](docs/adr/0002-pages-prepared-not-activated.md)).

## Components and data flow

```mermaid
---
title: Components and checks
---
flowchart TB
  pub["public/: HTML, CSS, filter.js, site.js"] --> build["scripts/build-site.mjs"]
  devlog["devlog/: HTML per loop"] --> build
  build --> out["_site/ (ignored by git)"]
  out --> serve["scripts/serve.mjs on 127.0.0.1:4173"]
  serve --> e2e["tests/e2e: Playwright and axe"]
  out --> links["scripts/check-links.mjs"]
  md["Markdown: README, labs, docs"] --> links
  md --> mer["scripts/check-mermaid.mjs"]
  pf["scripts/preflight.sh"] --> unit["tests/unit: node:test"]
  pub --> unit
  pf --> evid["evidence/preflight/*.json, *.txt"]
```

_Scope: the code in this repository. Last reviewed: 2026-12-19._ Each arrow is a read: nothing writes into `public/` or `devlog/` automatically. `filter.js` holds pure functions and is shared by the browser (`site.js`) and the unit tests. Left out: formatting and HTML/Markdown linters, which read every file.

| Component             | Responsibility                                          | Lives in                                                 |
| --------------------- | ------------------------------------------------------- | -------------------------------------------------------- |
| Site pages            | Home, learn, concepts, evidence, research, roadmap, 404 | `public/*.html`                                          |
| Visual system         | Colours, type, status chips, layout; light and dark     | `public/assets/css/site.css`                             |
| Search and menu       | Progressive enhancement only                            | `public/assets/js/site.js`, `filter.js`                  |
| Labs                  | The curriculum, source of truth for lesson content      | `labs/NN-*/README.md`                                    |
| Preflight             | Read-only host check, text or JSON                      | `scripts/preflight.sh`                                   |
| Site build and server | Assemble `_site/`, serve it locally                     | `scripts/build-site.mjs`, `scripts/serve.mjs`            |
| Checks                | Links, Mermaid, unit and browser tests                  | `scripts/check-*.mjs`, `tests/`                          |
| Experiments           | Code that runs today: shared inputs, tests in CI        | `experiments/<name>/`                                    |
| Episode labs          | One episode's code; a manifest runs it in CI            | `labs/epNN-*/lab.json`, `scripts/check-episode-labs.mjs` |
| Evidence              | Recorded outputs behind every measured claim            | `evidence/`                                              |
| Loop records          | Mission, report, devlog                                 | `loops/`, `devlog/`                                      |

Dependency rule: the site never depends on Node.js at run time; Node.js is for checks only.

## Main flow: a reader checks their host

```mermaid
---
title: Running the preflight
---
sequenceDiagram
  actor R as Reader
  participant P as preflight.sh
  participant H as Host system
  R->>P: bash scripts/preflight.sh
  P->>H: uname, /proc/cpuinfo, /proc/meminfo, df
  P->>H: bash and coreutils versions, which git rustup bazel
  H-->>P: facts
  P-->>R: table of checks and verdict ready or not_ready
  R->>R: compare with evidence/preflight
```

_Scope: lab 00's main action. Last reviewed: 2026-12-19._ The script only reads, and always exits 0 when it ran, so a `not_ready` verdict is information, not an error. If a probe is unavailable (for example no `/proc/cpuinfo`), the check is reported as a warning rather than failing silently.

## Constraints and trade-offs

| Choice                                            | Why                                                    | Cost we accept                                      | Decision                                                     |
| ------------------------------------------------- | ------------------------------------------------------ | --------------------------------------------------- | ------------------------------------------------------------ |
| Plain HTML/CSS, no generator                      | Readable source, no build, no dependencies at run time | Header and footer duplicated across pages           | [ADR 0001](docs/adr/0001-static-site-and-node-tooling.md)    |
| Lab content in READMEs and summarised on the site | GitHub readers and site readers both served            | Two places to update; README is the source of truth | ADR 0001                                                     |
| Bash preflight                                    | Runs before anything is installed                      | Linux and GNU tools only                            | ADR 0001                                                     |
| No bootstrap on this host                         | 15.5 GiB < 32 GiB                                      | No measured lab beyond 00                           | [ADR 0003](docs/adr/0003-no-bootstrap-on-undersized-host.md) |
| Pages deploys on push to `main`                   | Live site always equals `main`                         | `main` must stay green; integration is the gate     | [ADR 0004](docs/adr/0004-pages-live-deploy-on-push.md)       |

## Where things live

See the [repository map](README.md#repository-map) in the README.
