# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org/).

## [Unreleased]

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
