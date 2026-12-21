# STATUS · Rattle Lab

> Where the project stands, verified. Last updated: 2026-12-21 · Loop 007 delivered for review (Loops 001 to 006a still awaiting the owner's acceptance)

## Summary

The educational foundation is in place: ten lab READMEs, docs, a static website tested locally in a real browser, a read-only host preflight with one recorded result, CI, and a live website at <https://sonixz.github.io/rattle-lab/>, checked live on desktop and phone (Loop 002). The landing page is now short, with three entry points (Loop 003). **AnTT, the proof checker, has been built here and gave the expected verdicts on one upstream fixture pair; no Rattle code has been compiled and no lab proof has been checked.** The maintainer host does not meet upstream's build requirements.

## Verified state

| Area                        | State                                                                                                                                               | Evidence                                                                           |
| --------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| Upstream pin                | `3237c1496bb7…`, 2026-12-17, Apache-2.0                                                                                                             | [evidence/upstream-pin.md](evidence/upstream-pin.md)                               |
| Preflight (maintainer host) | `not_ready`: memory 15.5 GiB (< 32), rustup missing, bazel missing (warn)                                                                           | [evidence/preflight/](evidence/preflight/2026-12-19-maintainer-host.txt)           |
| Labs 00–09                  | written; lab 00 preflight measured; all builds and proof checks `not_run`                                                                           | [labs/](labs/README.md)                                                            |
| Website                     | 10 pages + devlog; short landing, 3 entry points; html-validate, links, Playwright desktop + mobile, axe                                            | [loops/003-report.json](loops/003-report.json)                                     |
| Site performance            | load already fast before (about 11 KB, 0.7 s throttled phone); landing 621 → 244 words; timings unchanged                                           | [evidence/perf/](evidence/perf/README.md)                                          |
| AnTT (checker) build        | built from source: about 22 min, 6.1 GiB peak under a 10 GiB cap; Russell fixture pair as expected                                                  | [evidence/antt/](evidence/antt/README.md)                                          |
| Episodes                    | episode 1 words approved, corrected deck and preview film exist (not watched by the owner); episode 2 roadmap proposed; nothing published           | [docs/blockers.md](docs/blockers.md), [docs/ep02-roadmap.md](docs/ep02-roadmap.md) |
| Narration                   | Daniel on `eleven_v4`: 33 takes, retakes of v05, v26, v27 done; 689.0 s; 4,381 credits of the 20,000 cap, reported by media; not heard by the owner | [docs/blockers.md](docs/blockers.md)                                               |
| Studio integration          | 4 branches merge cleanly locally and every suite passes (dry-run exit 0, 2026-12-21); none pushed (owner's rule)                                    | [evidence/integration/](evidence/integration/2026-12-21-dry-run-loop-007.md)       |
| CI                          | first run green on GitHub (run 50520373505, commit 980736c), incl. gitleaks full-history scan                                                       | `.github/workflows/ci.yml`                                                         |
| Pages                       | live at <https://sonixz.github.io/rattle-lab/>; deploys on push to `main`; live check passed 2026-12-19                                             | [evidence/live/](evidence/live/2026-12-19-live-check.md)                           |
| Build options               | sourced research; standard runners too small; paid options need owner approval; nothing provisioned                                                 | [docs/build-options.md](docs/build-options.md)                                     |
| Parallel work               | 3 branches (design, editorial, media) in `studio/`; none merged yet; rules proposed                                                                 | [docs/integration.md](docs/integration.md)                                         |
| Dev dependencies            | `npm audit`: 4 low-severity findings in dev-only tooling, none in anything shipped                                                                  | loop report                                                                        |

## Not done, and why

- **Rattle compiler bootstrap:** host has 15.5 GiB of memory; upstream reports 32 GiB. Needs a larger host and the owner's approval. (AnTT alone fits and was built.)
- **Independent reader test** of the preflight and labs: not yet arranged.
- **Merging the studio branches:** the dry-run passes, but editorial must read design's claim resolutions and the owner must listen and watch first (see the [blockers register](docs/blockers.md)).
- **Blog:** planned, not built ([plan](docs/pages-blog-plan.md)).
- **Publishing videos:** a hard stop until the owner decides.
