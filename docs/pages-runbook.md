# GitHub Pages runbook

How to publish the website. **Status: prepared, not activated.** In Loop 001 nothing was changed in the repository's remote settings and nothing was deployed. Activation is planned for Loop 002 and needs the owner's approval.

## What is ready

- `public/` — the site, plain HTML, CSS and a small optional script. No build step beyond copying.
- `scripts/build-site.mjs` — assembles `_site/`: `public/` at the root, `devlog/` under `/devlog/`, and an empty `.nojekyll`.
- `.github/workflows/pages.yml` — builds, checks and deploys `_site/` with the official Pages actions. It runs **only when started by hand** (`workflow_dispatch`); it has no `push` trigger.
- All internal links are relative, so the site works under the project path `https://sonixz.github.io/rattle-lab/`.

## Expected URL

`https://sonixz.github.io/rattle-lab/` (GitHub's default for a project site of the `sonixz` account). This URL does not serve the lab until the steps below are done.

## Activation steps (Loop 002, with approval)

```mermaid
---
title: Activating GitHub Pages
---
flowchart TB
  a["Owner approves activation"] --> b["Settings, Pages: Source = GitHub Actions"]
  b --> c["Actions: run 'Pages' workflow on main"]
  c --> d{"Build and checks pass?"}
  d -->|"no"| fix["Fix on a branch, CI green, merge"]
  fix --> c
  d -->|"yes"| e["Deploy job publishes _site"]
  e --> f["Open the URL on desktop and phone"]
  f --> g["Record evidence in the loop report"]
  g --> h{"Add push trigger?"}
  h -->|"owner decides"| i["Edit pages.yml in a reviewed commit"]
```

_Scope: first publication of the site. Last reviewed: 2026-12-19._ The only remote setting change is the Pages source; it is made by the owner, or by an agent only with explicit approval. Each deployment goes through the same checks as CI. Left out: a custom domain, which is not planned.

1. **Approval.** The owner confirms that the site may go public.
2. **Settings.** In the repository on GitHub: _Settings → Pages → Build and deployment → Source: GitHub Actions_. Equivalent with the CLI (owner's account):

   ```sh
   gh api -X POST repos/sonixz/rattle-lab/pages -f build_type=workflow
   ```

3. **Run.** _Actions → Pages → Run workflow_ on `main`, or `gh workflow run pages.yml --ref main`.
4. **Check.** The workflow's summary shows the deployed URL. Open it on a desktop browser and on a phone. Walk the same flows as the smoke test: home → learn → a lab → evidence; search; mobile menu.
5. **Record.** URL, workflow run link, date and what was checked go into the loop report and devlog.
6. **Optional, owner's decision:** add `push: branches: [main]` to `pages.yml` so each merge deploys.

## Rollback

- **Bad content:** revert the commit on `main`, then run the workflow again; Pages serves the new artifact.
- **Take the site down:** _Settings → Pages → Unpublish site_, or `gh api -X DELETE repos/sonixz/rattle-lab/pages`.

## Security notes

- The workflow uses `GITHUB_TOKEN` only, with `pages: write` and `id-token: write` on the deploy job and `contents: read` elsewhere. No other secret exists or is needed.
- Actions are pinned to full commit SHAs.
- The site makes no external requests and sets no cookies; keep it that way (the browser test fails if a page requests another origin).
