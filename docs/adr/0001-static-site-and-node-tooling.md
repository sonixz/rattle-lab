# ADR 0001 · Static site in plain HTML/CSS, Node.js for tooling only

- **Date:** 2026-12-19
- **Status:** proposed (assumed in the mission: "static HTML/CSS and minimal JS, responsive, no tracking or backend"; awaiting owner confirmation)
- **Loop:** 001

## Context

The product is an educational repository and a website for GitHub Pages. The mission asks for a static, responsive site with no tracking and no backend, and for checks (format, lint, types, unit tests, a real-browser smoke test, accessibility) that run the same locally and in CI. The actual subject, Rattle, cannot be built on the maintainer host yet, so the repository's own code is small: a preflight script, a site, and checks.

## Decision

- **Site:** hand-written HTML and CSS in `public/`, with one small ES module for search and the mobile menu. Every page works without JavaScript. No framework, no bundler, no external fonts or requests.
- **Preflight:** Bash, because the people who need it are about to run upstream's Bash bootstrap on Linux, and it must work before anything else is installed.
- **Tooling language:** JavaScript on Node.js (22+, 24 recommended), type-checked with TypeScript in strict `checkJs` mode. Tools: Prettier, html-validate, markdownlint-cli2, `node:test`, Playwright with axe-core.

## Alternatives considered

| Option                                                | Why not now                                                                                                                                             |
| ----------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Static site generator (Astro, Eleventy, Hugo, Jekyll) | Adds a build and a dependency tree for about seven pages; harder for a newcomer to read the source. Reconsider if pages are generated from lab READMEs. |
| Python tooling (pytest, a link checker)               | Playwright and axe are first-class in Node; one ecosystem is simpler than two.                                                                          |
| Rust tooling                                          | Would match the subject, but no Rust toolchain is installed on the host and it is not needed for a static site.                                         |

## Consequences

- A contributor needs Node.js only to run checks, not to read or edit the site.
- Shared header and footer are duplicated across pages; a change to navigation touches every page. Acceptable at this size; revisit with a generator if pages multiply.
- Lab content exists twice (lab README and the Learn page). The lab README is the source of truth; the Learn page is a summary.
