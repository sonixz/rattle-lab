# ADR 0004 · GitHub Pages live, deployed from main on every push

- **Status:** assumed. Pages activation itself was authorised by the owner on 2026-12-19; the push trigger is the integrator's default and waits for the owner's confirmation.
- **Date:** 2026-12-19 · Loop 002
- **Supersedes:** [ADR 0002](0002-pages-prepared-not-activated.md)

## Context

In Loop 001 the Pages workflow was prepared and could only be run by hand. In Loop 002 the owner authorised activation with the credentials that already existed, and parallel branches will land on `main` through one integrator. GitHub Pages costs nothing on a public repository.

## Decision

- Pages is enabled with the source "GitHub Actions" (`build_type: workflow`). It was done with the existing `gh` login, through `POST /repos/sonixz/rattle-lab/pages`. No new token, key or scope was created.
- `pages.yml` runs on every push to `main` and when started by hand. Lint, unit tests and the local link check run before the upload.
- The site is built with `SITE_BASE` set to the base path that `configure-pages` reports (`/rattle-lab`). The build uses it to make the links in `404.html` absolute, because Pages serves that page at the depth of whatever URL was missing.
- Only `public/` and `devlog/` are published. `studio/` (design, editorial, media) never is, so merging a media branch cannot publish a video.

## Alternatives

- **Keep manual-only runs:** the live site would drift behind `main`, and every merge would need an extra step.
- **Deploy from a branch (`gh-pages`):** this needs a built branch with write access from the workflow, and gives a second place for mistakes.
- **A `<base href>` tag in 404.html:** it would also redirect the in-page skip link (`#main`) to the home page.

## Consequences

- Whatever merges into `main` goes live within minutes, so the integration checks in [integration.md](../integration.md) are the gate.
- To return to manual-only deploys, remove the `push` trigger from `pages.yml`. To take the site down, use Settings → Pages, or `gh api -X DELETE repos/sonixz/rattle-lab/pages` (owner's decision).
