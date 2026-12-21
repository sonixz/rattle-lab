# CLAUDE.md · Rattle Lab

Way of working: read [LOOP.md](LOOP.md) first. Every task is a loop with a mission in `loops/`, a report, and a devlog page.

## What this repository is

An independent educational lab for Rattle and AnTT (upstream: `anthropics/rattle`, pinned at `3237c1496bb7566637d2bacf51c67d8c984d4e56`). Markdown labs, docs, a static site in `public/`, a read-only Bash preflight, and Node.js tooling for checks. Not affiliated with Anthropic.

## Commands

Use Node.js 24 (`.nvmrc`; 22 is the minimum, older versions break html-validate).

```sh
npm ci                            # install dev tools
npx playwright install chromium   # browser for e2e tests
npm run serve                     # build _site/ and serve on http://127.0.0.1:4173/
npm run format                    # Prettier (write); format:check to check
npm run lint                      # html-validate + markdownlint + Mermaid checks
npm run typecheck                 # tsc strict checkJs
npm test                          # node:test unit tests (runs the real preflight)
npm run test:links                # local links and anchors in _site/ and Markdown
npm run test:e2e                  # Playwright desktop + mobile, axe
npm run check                     # everything above, as in CI
node scripts/measure-perf.mjs URL --out evidence/perf/FILE.json   # load and scroll timings, desktop + throttled mobile
node scripts/check-live.mjs URL   # every page and asset of a deployed copy
bash scripts/preflight.sh [--json] [--out FILE]
bash scripts/integration-dry-run.sh [--out FILE] [--frozen DIR]   # merge studio branches in a temp worktree and run every check; changes no branch
```

## Conventions

- Conventional Commits; English; Keep a Changelog; SemVer.
- Evidence first: never mark anything measured or verified without a recorded command and output in `evidence/`. Unrun checks are `not_run` with a reason.
- Code snippets are either quoted from upstream (file named) or labelled "sketch, not compiled or checked".
- Links to upstream use the pinned revision.
- Lab READMEs are the source of truth; `public/learn.html` summarises them. Update both.
- Pages share a duplicated header and footer: change navigation on every page. Main navigation: Home, Episodes, Blog (owner, 2026-12-21). Internal records (devlog, decisions, reports, loop roadmap, evidence board) stay in the repository and are linked from About, never from the main navigation or footer.
- The landing page stays short (under 350 words, checked by a browser test): a question, three entry points (Episodes, Blog, Code), why, proven vs not yet. Detail goes one click deeper (sub-pages, `<details>`), and the rich docs stay in the repository.
- No speed claim without a before/after run of `node scripts/measure-perf.mjs` recorded in `evidence/perf/`.
- Never commit secrets, user names, home paths or private session content. Never change remote repository settings or deploy without the owner's approval.
- Do not start a Rattle bootstrap without a passing preflight and the owner's approval.
