# INFRASTRUCTURE · Rattle Lab

> How the project is built, checked and (later) deployed. Last reviewed: 2026-12-19 · Loop: loop-001

## Environments

| Environment | Where                          | Purpose                                                  | URL                                                                      |
| ----------- | ------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------ |
| local       | contributor's machine          | development and preview                                  | `http://127.0.0.1:4173/` via `npm run serve`                             |
| CI          | GitHub Actions, `ubuntu-24.04` | the same checks as local, on every push and pull request | Actions tab of the repository                                            |
| production  | GitHub Pages                   | public site                                              | <https://sonixz.github.io/rattle-lab/>, live since 2026-12-19 (Loop 002) |

## Deployment

```mermaid
---
title: Deployment — from a commit to Pages
---
flowchart LR
  dev["Contributor"] -->|"git push"| repo[("GitHub repository")]
  repo -->|"push or PR"| ci["CI workflow: format, lint, types, tests, links, e2e, secrets scan"]
  repo -->|"push to main, or by hand"| pages["Pages workflow: lint, unit, links, build _site"]
  pages -->|"artifact"| host["GitHub Pages, live"]
  users(["Readers"]) -->|"HTTPS"| host
  pages -.->|"GITHUB_TOKEN only"| tok[("GitHub-provided token")]
```

_Scope: from a commit to the public site. Last reviewed: 2026-12-19._ CI runs on every push and pull request and must be green before merging. Each push to `main` deploys, after the checks ([ADR 0004](docs/adr/0004-pages-live-deploy-on-push.md)). The `github-pages` environment accepts only `main`. Only `public/` and `devlog/` are published; `studio/` never is. Parallel branches reach `main` through [the integration rules](docs/integration.md). Rollback: revert and push ([runbook](docs/pages-runbook.md)).

## CI

`.github/workflows/ci.yml` runs on `push` and `pull_request`:

1. checkout (full history, for the secret scan)
2. Node.js from `.nvmrc` (24), `npm ci`
3. `npm run format:check`, `npm run lint`, `npm run typecheck`, `npm test`, `npm run test:links`
4. `npx playwright install --with-deps chromium`, `npm run test:e2e`
5. gitleaks secret scan over the full history

These are the same commands as `npm run check` locally, plus the secret scan. All actions are pinned to commit SHAs. Permissions: `contents: read`.

## Secrets

| Name           | Used by          | Where it is stored                           |
| -------------- | ---------------- | -------------------------------------------- |
| `GITHUB_TOKEN` | Pages deploy job | Provided by GitHub per run; no stored secret |

No other secret exists. `.env` files are ignored; [`.env.example`](.env.example) documents that no variable is needed.

## Operations

- **Deploy:** automatic on push to `main`. See [docs/pages-runbook.md](docs/pages-runbook.md).
- **Roll back:** revert on `main` and push; or unpublish in Settings → Pages.
- **Live check:** `node scripts/check-live.mjs <url>` and Playwright with `PLAYWRIGHT_BASE_URL` ([evidence](evidence/live/2026-12-19-live-check.md)).
- **Logs and health:** GitHub Actions run logs. The site is static; there is nothing to monitor at run time.
- **Backups:** the Git repository is the backup. Evidence files are versioned like code.
- **Costs:** none expected: public repository, Actions minutes and Pages are free for public repositories under GitHub's standard terms (not verified against this account's plan). A future Rattle bootstrap needs a 32 GiB host. The free and paid options are compared in [docs/build-options.md](docs/build-options.md); any spending is the owner's decision.

## Toolchain host (for later loops)

Building Rattle is not part of this infrastructure yet. Requirements per upstream: x86-64 Linux, 12 cores and 32 GiB of memory for 4–6 hours, rustup, network. Check with `bash scripts/preflight.sh`.
