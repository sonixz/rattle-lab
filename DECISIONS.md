# DECISIONS · Rattle Lab

> Significant choices, with their status. Detailed records live in [docs/adr/](docs/adr/) (ADR standard). Nothing is marked confirmed unless the owner confirmed it. Last reviewed: 2026-12-19 · Loop: loop-001

| #   | Date       | Decision                                                                                                         | Status                     | Who                     | Record                                                       |
| --- | ---------- | ---------------------------------------------------------------------------------------------------------------- | -------------------------- | ----------------------- | ------------------------------------------------------------ |
| D1  | 2026-12-19 | Public repository `sonixz/rattle-lab`, rich READMEs, educational site planned for GitHub Pages                   | **confirmed** by the owner | owner                   | mission brief                                                |
| D2  | 2026-12-19 | Public documentation in English                                                                                  | assumed                    | mission brief           | —                                                            |
| D3  | 2026-12-19 | Apache-2.0 for original files; respect upstream notices; copyright holder left as placeholder                    | assumed                    | mission brief           | [LICENSE](LICENSE), [NOTICE](NOTICE)                         |
| D4  | 2026-12-19 | Distinct scientific-lab visual identity; static HTML/CSS, minimal JS, no tracking, no backend                    | assumed                    | mission brief           | [ADR 0001](docs/adr/0001-static-site-and-node-tooling.md)    |
| D5  | 2026-12-19 | Node.js 22+ (24 recommended) for tooling only; Bash for the preflight                                            | proposed                   | agent                   | [ADR 0001](docs/adr/0001-static-site-and-node-tooling.md)    |
| D6  | 2026-12-19 | Pages prepared (manual-only workflow, runbook), activation in the next loop                                      | deferred                   | mission brief           | [ADR 0002](docs/adr/0002-pages-prepared-not-activated.md)    |
| D7  | 2026-12-19 | No toolchain bootstrap on the maintainer host (15.5 GiB < 32 GiB)                                                | proposed                   | agent, per mission rule | [ADR 0003](docs/adr/0003-no-bootstrap-on-undersized-host.md) |
| D8  | 2026-12-19 | Pin upstream at `3237c1496bb7…` and link only to that revision                                                   | proposed                   | agent                   | [evidence/upstream-pin.md](evidence/upstream-pin.md)         |
| D9  | 2026-12-19 | Status vocabulary: measured, outlined, planned, not_run, blocked; "verified" reserved for checked proofs         | proposed                   | agent                   | [docs/methodology.md](docs/methodology.md)                   |
| D10 | 2026-12-19 | Labs 06 (state machine) and 07 (access control) are original exercises; no dedicated upstream example identified | proposed                   | agent                   | lab READMEs                                                  |

## Context for the proposed items

- **D5:** Playwright and axe give a real-browser smoke test and an accessibility check in one ecosystem. Alternatives (Python, a site generator) are in ADR 0001.
- **D7:** a failed multi-hour build on an undersized host would cost the owner's machine time and teach little. Alternative: a rented 32 GiB host, for the owner to decide (Loop 003).
- **D8:** upstream is a research preview with no promise of stability; pinning keeps lessons consistent.
- **D9:** separates our measurements from plans and from upstream's statements, which the mission requires.
