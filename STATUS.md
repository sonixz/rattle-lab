# STATUS · Rattle Lab

> Where the project stands, verified. Last updated: 2026-12-19 · after Loop 001 (awaiting the owner's review)

## Summary

The educational foundation is in place: ten lab READMEs, docs, a static website tested locally in a real browser, a read-only host preflight with one recorded result, CI, and a GitHub Pages workflow that is prepared but not activated. **No Rattle code has been compiled and no proof has been checked in this lab.** The maintainer host does not meet upstream's build requirements.

## Verified state

| Area                        | State                                                                                                     | Evidence                                                                 |
| --------------------------- | --------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| Upstream pin                | `3237c1496bb7…`, 2026-12-17, Apache-2.0                                                                   | [evidence/upstream-pin.md](evidence/upstream-pin.md)                     |
| Preflight (maintainer host) | `not_ready`: memory 15.5 GiB (< 32), rustup missing, bazel missing (warn)                                 | [evidence/preflight/](evidence/preflight/2026-12-19-maintainer-host.txt) |
| Labs 00–09                  | written; lab 00 preflight measured; all builds and proof checks `not_run`                                 | [labs/](labs/README.md)                                                  |
| Website                     | 7 pages + devlog; passes html-validate, link check, Playwright desktop and mobile, axe (WCAG 2.2 AA tags) | [loops/001-report.json](loops/001-report.json)                           |
| CI                          | workflow defined; first run happens on the first push                                                     | `.github/workflows/ci.yml`                                               |
| Pages                       | workflow prepared (manual only); not activated; no public URL                                             | [docs/pages-runbook.md](docs/pages-runbook.md)                           |
| Dev dependencies            | `npm audit`: 4 low-severity findings in dev-only tooling, none in anything shipped                        | loop report                                                              |

## Not done, and why

- **Toolchain bootstrap:** host has 15.5 GiB of memory; upstream reports 32 GiB. Needs a larger host and the owner's approval.
- **Independent reader test** of the preflight and labs: not yet arranged.
- **Live site check:** Pages not activated by design in Loop 001.
