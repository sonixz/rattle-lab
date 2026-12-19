# ADR 0002 · GitHub Pages prepared, activation deferred to Loop 002

- **Date:** 2026-12-19
- **Status:** deferred by the owner's mission brief (Loop 001 prepares, the next loop activates after local validation)
- **Superseded by:** [ADR 0004](0004-pages-live-deploy-on-push.md) (Loop 002, Pages enabled).
- **Loop:** 001

## Context

The owner wants a public site on GitHub Pages. The mission forbids changing remote repository settings in Loop 001 and asks for a locally validated site plus a deployment procedure.

## Decision

Ship `.github/workflows/pages.yml` with only a `workflow_dispatch` trigger, and a [runbook](../pages-runbook.md). Do not enable Pages, do not run the workflow.

## Alternatives considered

- **Deploy from a `gh-pages` branch:** more moving parts, and the branch would duplicate content.
- **Keep the workflow out of the repository until Loop 002:** less ready; the workflow could not be reviewed with the rest.

## Consequences

- No public URL exists yet. The site is validated locally only.
- Loop 002 needs one settings change (Pages source: GitHub Actions) and one manual run.
