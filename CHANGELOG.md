# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Loop 009

- Changed the public site (preview, not deployed): main navigation and footer are Home, Episodes and Blog on every page; new `episodes.html` with the five episodes and a plain status; Home rewritten to purpose; the blog index gathers articles and the experiment records; internal pages keep their URLs and are linked from About.
- Added `docs/contracts/episode-labs.md`, `scripts/check-episode-labs.mjs` and its unit tests; CI runs every episode lab in one step.
- Added `docs/handoffs/2026-12-21-ep02-deck.md` for Fable and editorial. Decisions D34 (confirmed) and D35 (proposed).
- Published the redesign (owner's go, 2026-12-21). Fixed the lab note: Rattle's proofs are about MIR with a trusted front end, not about the source; added the case-aliasing limit.
- Added the integration dry-run of EP03 to EP05, the F1 probe and its evidence (EP03's server reads a denied file on a case-insensitive drive), contract v1.1 (path identity), blocker S1, and `docs/handoffs/2026-12-21-integration-ep03-05.md`.

### Loop 008

- Added `experiments/ep02-file-authz/`: one file authorization engine in Python and Rust (no dependencies), shared policy, 32 cases and 6 invalid policies, a tool for the differential run and three mutations, and an AnTT model of the decision rule with three proofs.
- Added `evidence/ep02/2026-12-21-experiment.md` with the raw run, and `evidence/ep02/2026-12-21-rattle-toolchain-audit.md`.
- Added the blog: `public/blog/` with a first lab note, a "Lab notes" footer link on every page, a unit test of the blog's rules and of no media on the site; an EP02 entry on the Experiments page.
- Changed CI: runs the EP02 experiment (Python, Rust, mutations). Added `docs/handoffs/2026-12-21-ep02-evidence.md`; decisions D31–D33; EP02 roadmap, blockers and blog plan updated.

### Loop 007

- Added `evidence/audit/2026-12-21-branches-and-deliverables.md`: every branch, handoff, deliverable and session, read only; what exists and what does not.
- Added `evidence/integration/2026-12-21-dry-run-loop-007.md`: the four-branch dry-run exits 0 for the first time (cinematic deck 62 of 62).
- Added `docs/blockers.md`, one register of factual, merge, episode 2 and site blockers, with state and evidence.
- Added `docs/ep02-roadmap.md` (Python, Rust, Rattle) and its source quotes in `evidence/ep02/`; `docs/pages-blog-plan.md`; decisions D28 to D30.

### Loop 006a

- Changed `scripts/integration-dry-run.sh`: runs each episode deck's own test suite and type check, and takes `--frozen DIR` for a folder whose copies are a frozen test fixture.
- Added `evidence/integration/2026-12-20-dry-run-loop-006a.md`: editorial `ca95bdb`, design, media `b4621fe` and Fable `9041f48` merged and tested locally; the deck's on-screen words checked against the fact-check fixes and the upstream pin.
- Changed `docs/ep01-long.md` (state, merge order, factual and merge blockers), the integration table, decision D27 (proposed).

### Loop 006

- Added `evidence/integration/2026-12-20-dry-run-loop-006.md`: the four live studio branches (editorial draft 3, design, media, corrected Fable) merged and tested locally.
- Changed `docs/ep01-long.md` to the owner's production decisions (Daniel on `eleven_v4`, cap 20,000 credits spent by media only, D25), draft 3's 34 scenes, the corrected Fable session, a production order and the blockers; decisions D24 confirmed, D26 proposed.
- Changed `.prettierignore`: local trial and audio folders under `studio/` are skipped, at media's request.

### Loop 005

- Added `scripts/integration-dry-run.sh`: merges the studio branches in a temporary worktree from `main`, runs the root check, each area's tests, a drift check, gitleaks and a privacy scan, and changes no branch.
- Added `docs/ep01-long.md`, the contract for the 10–12 minute episode 1, and `evidence/integration/2026-12-20-dry-run.md`.
- Changed integration rules (dry-run gate, Fable area, push and merge blockers), narration facts measured on the account by media, decisions D21–D24.

### Loop 004

- Added `docs/narration-production.md`: ElevenLabs v4 facts verified against official pages, credential status by presence only, voice audition procedure, v4 settings, episode 1 timing table, credit estimate, shared narration contract and gates (no paid call made).
- Changed the pilot plan: real `eleven_v4` narration instead of a placeholder (D19); proposed contract D20; generated audio ignored under `studio/`.

### Loop 003

- Changed: the landing page is short: one question, three entry points (Experiments, Watch, Learn), why the lab exists, proven vs not yet. 621 → 244 visible words.
- Changed: navigation on every page is Experiments, Watch, Learn, About. Concepts, evidence, method, roadmap and devlog sit one click deeper (footer, About).
- Changed: each lab on the Learn page shows a one-line summary, with its detail in a `<details>` element; links to `learn.html#lab-NN` open that lab.
- Changed: the sticky header has a solid background instead of a blur. Unused CSS was removed.
- Added: Experiments, Watch and About pages.
- Added: `scripts/measure-perf.mjs` (load and scroll timings, desktop and throttled mobile) and before/after records in `evidence/perf/`.
- Added: AnTT-only build evidence in `evidence/antt/` (memory-capped; Russell fixture pair checked with both kernels).
- Added: `docs/episodes-pilot.md`, a 5-episode pilot plan; nothing published.
- Added: decisions D15–D18; browser tests for the short landing, the Watch page and progressive disclosure.

### Loop 002

### Added

- Loop 002: GitHub Pages enabled (source GitHub Actions); the site is live at <https://sonixz.github.io/rattle-lab/> and was checked live on desktop and phone.
- `scripts/check-live.mjs`: crawls every local link of the built site against the live copy.
- `PLAYWRIGHT_BASE_URL` runs the browser tests against any deployed copy.
- `docs/build-options.md`: sourced prerequisites for building Rattle, and the free and paid ways to do it.
- `docs/integration.md`: area ownership, merge order and checks for parallel branches.
- ADR 0004, decisions D11–D14, live evidence in `evidence/live/`, devlog page for Loop 002.

### Changed

- The Pages workflow deploys on every push to `main`, building with the Pages base path.

### Fixed

- `404.html` links and assets work at any depth under `/rattle-lab/`.

## [0.1.0] - 2026-12-19

### Added

- Loop 001 foundation: mission, `LOOP.md`, report and devlog.
- Root README with learning path, prerequisites, status, diagrams, methodology and repository map.
- Ten lab READMEs (00 toolchain to 09 agent experiment) and a lab index.
- Docs: concepts, glossary, setup and reproducibility, methodology, sources, roadmap, GitHub Pages runbook, ADRs 0001–0003.
- Project documents: VISION, PRODUCT, ARCHITECTURE, INFRASTRUCTURE, DECISIONS, STATUS, BACKLOG.
- Static website in `public/`: home, learn (searchable labs), concepts and glossary, evidence, research, roadmap, 404; light and dark; responsive; no external requests.
- `scripts/preflight.sh`: read-only host check with text and JSON output.
- Evidence: pinned upstream revision `3237c14`, preflight result of the maintainer host.
- Tooling: Prettier, html-validate, markdownlint, TypeScript `checkJs`, `node:test` unit tests, Playwright and axe browser tests, link and Mermaid checkers.
- CI workflow and a manual-only GitHub Pages workflow.
- Apache-2.0 license, NOTICE, CONTRIBUTING, SECURITY, CLAUDE.md.

[Unreleased]: https://github.com/sonixz/rattle-lab/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/sonixz/rattle-lab/commits/main
