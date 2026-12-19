# Loop 002 — Pages live, build options and integration on main · Rattle Lab

> Mission rendered by loop0 · 2026-12-19 · save as `loops/002-mission.md` before building
> Project: `rattle-lab` · Loop: `loop-002` · Repository: existing — inspect before changing · Size: medium

## Objective
Put the Loop 001 site live on GitHub Pages with the credentials that already exist, verify the live site in a real browser on desktop and mobile, write a sourced note on how Rattle could be built and at what cost class, and set the integration rules for the parallel branches (studio design, media pipeline, editorial) so main stays green and nobody's work is overwritten.

## Context
- Loop 001 delivered labs 00-09, docs, the static site in public/ and a prepared Pages workflow (workflow_dispatch only); commits 980736c and cc566da, CI green; still awaiting the owner's formal acceptance.
- Repository sonixz/rattle-lab is public; the existing gh login has admin on it (scopes repo, read:org, gist). Pages is not enabled (API 404). GitHub Pages on a public repository has no charge.
- Parallel worktrees exist on am/rattle-lab-studio-design and am/rattle-lab-media-engineering, both at cc566da; editorial has no branch yet.
- Maintainer host: 12 cores, 15.5 GiB RAM, WSL2; upstream asks 32 GiB for a 4-6 h bootstrap; preflight says not ready.

## Request (user’s words)
> Owner now authorizes parallel work and asks to advance the roadmap. Coordinate integration on main; proceed with Loop 002 Pages activation and live verification if authorized by existing credentials, no credential escalation. Also research Rattle build prerequisites and options without provisioning paid infrastructure or starting heavy build. Other agents will work on isolated branches for studio design, media pipeline and editorial. Do not overwrite their work; report Pages blockers and integration plan. Use Loop0 and Second Brain, stop at external spending or publication of videos.

## The promise — mandatory
The product's promise makes these mandatory. They are in scope even if the loop is small.

- Evidence first: the site says live only once the live check ran and is recorded.
- Independent lab: no upstream affiliation implied on the public site.

## Decisions
### Confirmed by the user — requirements
- **Pages activation credential:** Use the existing gh login (admin on the repo) to enable Pages with build_type workflow; no new credential. — Owner: 'proceed with Loop 002 Pages activation and live verification if authorized by existing credentials, no credential escalation'.
- **Build infrastructure:** Research only; any paid option waits for the owner's approval. — Owner: 'without provisioning paid infrastructure or starting heavy build'.

### Assumed — revisit if the environment says otherwise
- **Deploy trigger:** Deploy on push to main plus workflow_dispatch, gated by lint, unit tests and link checks. — Keeps the live site equal to main once integration goes through main; the owner can revert to manual only.
- **Integration:** This session integrates on main; other agents keep their own branches and are merged with --no-ff after CI is green, in order editorial, studio design, media. — Owner: 'Coordinate integration on main ... Do not overwrite their work'.

## Carried over — not finished
These items were not completed according to the previous report. They are not done.

- Owner acceptance of Loop 001 (pending).
- Pages activation and live check (this loop).
- 404.html links on deep paths (this loop).
- Independent reader test (not_run).
- Bootstrap on a 32 GiB host (blocked; research in this loop).
- Read the AnTT primer and the Verus guide.
- 4 low-severity dev-only npm audit findings.
- Confirm English and Apache-2.0; fill the copyright holder in LICENSE and NOTICE.

## Scope
- Enable GitHub Pages with source GitHub Actions through the existing gh login; no new token, key or scope.
- Pages workflow: deploy on push to main and by hand, after the same checks as CI.
- Fix the 404 page so its links and assets work on deep paths under /rattle-lab/.
- Verify the live site: HTTP status of every page, Playwright desktop + mobile with axe against the live URL, a live link crawl, screenshots.
- docs/build-options.md: sourced Rattle build prerequisites and options (WSL2 limits, own Linux machine, GitHub standard and larger runners, rented VM, upstream artifacts) with cost class and go/no-go checks; no provisioning.
- docs/integration.md: branch and file ownership, merge order and rules for the parallel agents; integrate only branches that are green and that the owner or their author marked ready.
- Update README status, STATUS, ROADMAP, BACKLOG, CHANGELOG, runbook, the site's evidence and roadmap pages, report, devlog.

## Out of scope
- Any spending: larger runners, cloud VMs, paid plans, custom domain purchase.
- Rattle bootstrap or any heavy build.
- Publishing videos or media; merging the studio, media or editorial branches before they are ready and reviewed.
- Branch protection or other repository settings beyond enabling Pages.
- New tokens, keys or scope changes.

## Loop contract
Follow the loop described in `LOOP.md` at the repository root: **Mission** → **Discover** → **Plan** → **Build** → **Validate** → **Document** → **Report**. If `LOOP.md` is missing, say so in your report and follow these steps anyway.

For this loop:
- **Discover:** Check Pages API state, token scopes, repository visibility and the github-pages environment.
- **Validate:** Live Playwright run with PLAYWRIGHT_BASE_URL set to the Pages URL; live link crawl; curl of every page; screenshot desktop and phone.
- **Document:** Record live check output in evidence/live/; update the runbook with what actually happened.

## Acceptance criteria
- [ ] Experience: A reader opening the live URL on a phone sees the title and the learning-path button without scrolling.
- [ ] Experience: A mistyped deep link (e.g. /rattle-lab/labs/nope) shows a styled 404 whose buttons lead to real pages.
- [ ] Experience: A contributor agent reads docs/integration.md and knows which files are theirs and how to land work on main in under two minutes.
- [ ] https://sonixz.github.io/rattle-lab/ returns 200 and every page of the site returns 200 live; an unknown path returns the custom 404 with working styles and links.
- [ ] Playwright desktop + mobile with axe pass against the live URL, with the command and output recorded in evidence/.
- [ ] The Pages workflow run that deployed is green and linked in the report.
- [ ] docs/build-options.md cites a source for every requirement and marks each option free or needs-owner-approval; nothing was provisioned.
- [ ] docs/integration.md states branch ownership, merge order and the checks before a merge; no other branch was rewritten or force-pushed.
- [ ] npm run check passes locally and CI is green on main.
- [ ] Report validates with validate_report; Second Brain journal and decisions proposed.
- [ ] Real use: every form and main flow done in a real browser, as a user would (not only through tests that call the code directly), with screenshots or transcripts in the devlog; what is handed to the user to use (a link, a command, a password) is tried exactly as it is written to them; if that cannot run here, the check is `not_run`, carried over and named in the summary.
- [ ] This mission is saved as `loops/002-mission.md` and the report as `loops/002-report.json`.
- [ ] The project documents listed in `LOOP.md` and their diagrams are updated wherever this loop changed what they describe.
- [ ] If the devlog standard is on: `devlog/loop-002.html` tells this loop and is linked from `devlog/index.html`.

## Risks and unknowns
- Enabling Pages publishes the site to the public web; content was checked for private data in Loop 001 and is re-checked before deploy.
- Parallel agents may edit shared files (header/footer on every page, README, CHANGELOG); merge conflicts are resolved in their favour on their own areas and reported.
- Live CDN caching may delay the first live check.

## Honest reporting
The honest reporting rules in `LOOP.md` apply: a test is `passed` only if you ran it and saw it pass; anything not executed is `not_run`. Only the user accepts a loop.

## Report
Write `loops/002-report.json` (format in `LOOP.md`), starting from these values, then give the user a short summary. Do not add a status or acceptance field.

```json
{
  "schemaVersion": "loop0.report/1",
  "projectId": "rattle-lab",
  "loopId": "loop-002"
}
```
