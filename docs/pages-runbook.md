# GitHub Pages runbook

How the website is published. **Status: live since 2026-12-19 (Loop 002).** Pages was enabled with the owner's authorisation, using the existing `gh` login: no new token, key or scope. Decision record: [ADR 0004](adr/0004-pages-live-deploy-on-push.md).

## How it works

- `public/` is the site: plain HTML, CSS and a small, optional script.
- `scripts/build-site.mjs` assembles `_site/`: `public/` at the root, `devlog/` under `/devlog/`, and an empty `.nojekyll`. With `SITE_BASE` set, it makes the links in `404.html` absolute. Pages serves that page at the depth of whatever URL was missing, so relative links there would break.
- `.github/workflows/pages.yml` runs **on every push to `main`** and when started by hand. It runs lint, unit tests and the local link check, then rebuilds with the base path that `configure-pages` reports, uploads `_site/` and deploys it.
- Only `public/` and `devlog/` are published. `studio/` (design, editorial, media) never is.

## URL

<https://sonixz.github.io/rattle-lab/>. The `github-pages` environment only accepts deployments from allowed branches (`main`).

## What was done in Loop 002

```mermaid
---
title: Activating GitHub Pages, as done in Loop 002
---
flowchart TB
  a["Owner authorises activation with existing credentials"] --> b["gh api POST /pages, build_type=workflow"]
  b --> c["Push to main triggers the Pages workflow"]
  c --> d{"Checks pass?"}
  d -->|"no"| fix["Fix on main, push again"]
  fix --> c
  d -->|"yes"| e["Deploy job publishes _site"]
  e --> f["Live checks: curl, link crawl, Playwright and axe on desktop and phone"]
  f --> g["Evidence in evidence/live/, report and devlog"]
```

_Scope: the first publication of the site. Last reviewed: 2026-12-19._ The only remote setting that changed is the Pages source. Each deployment runs the same checks as CI. Left out: a custom domain, which is not planned.

1. **Authorisation.** The owner, 2026-12-19: "proceed with Loop 002 Pages activation and live verification if authorized by existing credentials, no credential escalation". The `gh` login already had admin rights on the public repository.
2. **Enable.** Command: `gh api -X POST repos/sonixz/rattle-lab/pages -f build_type=workflow`. Recorded in [evidence/live/pages-activation.md](../evidence/live/pages-activation.md).
3. **Deploy.** Commit `d08c551` was pushed to `main`, and Pages run `50540543093` deployed it (build and deploy jobs both succeeded).
4. **Check.** Every page returned 200 live; an unknown deep path returned the styled 404. The live link crawl, and Playwright on desktop and mobile with axe, passed. Recorded in [evidence/live/2026-12-19-live-check.md](../evidence/live/2026-12-19-live-check.md).

## Checking the live site again

```sh
curl -sI https://sonixz.github.io/rattle-lab/ | head -1
npm run build && node scripts/check-live.mjs https://sonixz.github.io/rattle-lab/
PLAYWRIGHT_BASE_URL=https://sonixz.github.io/rattle-lab/ npx playwright test
```

## Rollback

- **Bad content:** revert the commit on `main` and push. The push redeploys, and Pages serves the new artifact.
- **Back to manual deploys:** remove the `push` trigger from `pages.yml` (owner's decision).
- **Take the site down:** _Settings → Pages → Unpublish site_, or `gh api -X DELETE repos/sonixz/rattle-lab/pages`.

## Security notes

- The workflow uses `GITHUB_TOKEN` only, with `pages: write` and `id-token: write` on the deploy job and `contents: read` elsewhere. No other secret exists or is needed.
- Actions are pinned to full commit SHAs.
- The site makes no external requests and sets no cookies; keep it that way (the browser test fails if a page requests another origin).
