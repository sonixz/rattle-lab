# Loop 009 — Simpler public site (Home, Episodes, Blog); EP02 deck handoff; episode lab contract · Rattle Lab

> Mission rendered by loop0 · 2026-12-21 · save as `loops/009-mission.md` before building
> Project: `rattle-lab` · Loop: `loop-009` · Repository: existing — inspect before changing · Size: medium

## Objective
Make the public site easy to follow with three entries (Home, Episodes, Blog) while keeping every internal page and URL; hand Fable and editorial the EP02 evidence paths and claim boundary; give the parallel episode labs one integration contract checked in CI; keep the redesign as a local preview until the owner has seen it.

## Request (user’s words)
> Owner feedback: public site is hard to follow, too many internal notes. Simplify public navigation to Home (purpose), Episodes (clear roadmap/status), Blog/Experiments (curated articles). Keep internal devlogs, decisions and reports in repo, remove from prominent public navigation, preserve existing files/links. Coordinate with Fable for EP02 deck first; share Loop008 evidence paths with editorial. No paid host, audio or video. Prepare local preview before deploying redesign.
> 
> (Then:) Cadence accélérée: EP03 confié à fd0d2d32 (labs/ep03-mcp/), EP04/05 à 499b552f (labs/ep04-integration/ et labs/ep05-adversarial/), Fable EP02 et editorial en parallèle. Coordonne contrats et intégration, ne duplique pas leurs travaux. Après chaque livraison testée, enchaîne prochaine tâche indépendante sans attendre validation humaine sauf publication vidéo, coûts, sécurité ou changement irréversible. Limite charge machine, aucun bootstrap lourd Rattle sans accord. Priorité livrables code et decks plutôt que notes.

## Decisions
### Confirmed by the user — requirements
- **Public navigation:** Home, Episodes, Blog; internal records linked from About only — Owner, 2026-12-21
- **Deploy:** Redesign stays on a local branch until the owner has seen the preview — Owner, 2026-12-21

### Proposed — recommendations, not confirmed; you may revisit them with a stated reason
- **Episode lab contract:** labs/epNN-*/lab.json, one CI step runs all labs sequentially

## Carried over — not finished
These items were not completed according to the previous report. They are not done.

- D26-D30, D32 owner decisions
- P5 design's episode-01 page
- F6 owner watches episode 1
- AnTT model of path checks (M2, M3)

## Scope
- Handoff on main for Fable (EP02 deck) and editorial: evidence paths, numbers, AnTT model proof vs Rattle executable proof
- Main navigation and footer on every page: Home, Episodes, Blog; internal pages linked from About
- New Episodes page (five episodes, plain status); Home rewritten to purpose; Blog index gathers articles and experiment records
- Browser tests for navigation, Episodes page and reachability of kept pages; CLAUDE.md convention
- Episode lab contract (labs/epNN-*/lab.json), checker and runner, unit tests, one CI step
- Local preview of the redesign; no deploy before the owner has seen it

## Out of scope
- Deploying the redesign before the owner sees the preview
- Writing EP02's deck or script, or EP03-05 code (other sessions)
- Audio, video, paid hosts, a Rattle bootstrap
- Deleting any page or URL

## Loop contract
Follow the loop described in `LOOP.md` at the repository root: **Mission** → **Discover** → **Plan** → **Build** → **Validate** → **Document** → **Report**. If `LOOP.md` is missing, say so in your report and follow these steps anyway.

## Acceptance criteria
- [ ] Experience: A first-time visitor understands the site's purpose and finds the episodes in one click, on desktop and on a 390 px phone
- [ ] Experience: The owner can open the redesign locally with one URL before it is deployed
- [ ] Every public page shows exactly Home, Episodes, Blog in its main navigation; no devlog, roadmap, evidence or decisions link in the navigation or footer
- [ ] Every existing page keeps its URL and is reachable (About links the internal pages)
- [ ] The Episodes page lists five episodes, each with one status, none published, no media
- [ ] The handoff names every Loop 008 evidence path and the model-proof vs Rattle-proof distinction
- [ ] The episode lab checker refuses each broken rule and runs labs sequentially; CI runs it
- [ ] npm run check, gitleaks and the privacy grep pass
- [ ] Real use: every form and main flow done in a real browser, as a user would (not only through tests that call the code directly), with screenshots or transcripts in the devlog; what is handed to the user to use (a link, a command, a password) is tried exactly as it is written to them; if that cannot run here, the check is `not_run`, carried over and named in the summary.
- [ ] This mission is saved as `loops/009-mission.md` and the report as `loops/009-report.json`.
- [ ] The project documents listed in `LOOP.md` and their diagrams are updated wherever this loop changed what they describe.
- [ ] If the devlog standard is on: `devlog/loop-009.html` tells this loop and is linked from `devlog/index.html`.

## Risks and unknowns
- Studio branches edit public/ headers (design's watch.html, episode-01.html) and conflict at merge
- Episode titles 3-5 are working titles
- Episode 1 status wording depends on approvals editorial no longer counts

## Honest reporting
The honest reporting rules in `LOOP.md` apply: a test is `passed` only if you ran it and saw it pass; anything not executed is `not_run`. Only the user accepts a loop.

## Report
Write `loops/009-report.json` (format in `LOOP.md`), starting from these values, then give the user a short summary. Do not add a status or acceptance field.

```json
{
  "schemaVersion": "loop0.report/1",
  "projectId": "rattle-lab",
  "loopId": "loop-009"
}
```
