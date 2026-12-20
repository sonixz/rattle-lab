# Loop 006 — Local integration and validation of the long episode 1 · Rattle Lab

> Mission rendered by loop0 · 2026-12-20 · save as `loops/006-mission.md` before building
> Project: `rattle-lab` · Loop: `loop-006` · Repository: existing — inspect before changing · Size: medium

## Objective
Integrate the editorial draft 3, design, media and corrected Fable branches locally, validate the merged result with recorded evidence, update the shared contract on main to the owner's production decisions (Daniel, eleven_v4, cap 20,000 credits), and report blockers. Nothing pushed from studio branches, nothing published, no credits spent by the integrator.

## Context
- Loop 005 left a dry-run script and a long-episode contract on main (988b36a).
- Editorial committed draft 3 (890d36a): 34 scenes, 33 lines, 8,079 spoken characters, pace 13.8.
- Media committed the long-episode pipeline (2733bff, ac783d6) and holds the 20,000-credit cap; it generates takes outside git.
- The corrected Fable session 69a57453 runs on claude-fable-5-2 on am/rattle-ep01-fable-corrected.

## Request (user’s words)
> Owner green light for production credits; media authorized Daniel V4 up to 20k, corrected Fable session 69a57453 launched. Coordinate local integration and validation, no public publication or push of drafts yet. Report blockers.

## Decisions
### Confirmed by the user — requirements
- **Voice and budget:** Daniel on eleven_v4, hard cap 20,000 credits for episode 1 including retakes, managed by media only — Owner green light, 2026-12-19
- **Drafts stay local:** No push of studio branches until the owner approves each push — Owner: no public publication or push of drafts yet

### Proposed — recommendations, not confirmed; you may revisit them with a stated reason
- **Committed take records path:** studio/media/narration/ep01/ for records and timing, takes outside git — Media writes only in studio/media/; studio/narration/ has no owner

## Scope
- Re-run scripts/integration-dry-run.sh on the current heads, include the Fable branch, record evidence.
- Apply integrator requests that are on shared files: .prettierignore for local trials and audio.
- Update docs/ep01-long.md, docs/integration.md, DECISIONS, STATUS, CHANGELOG, roadmap and devlog to the owner's decisions and the new heads.
- Report push, merge and production blockers.

## Out of scope
- Pushing or merging any studio branch.
- Any paid ElevenLabs call by the integrator.
- Publishing audio, video or YouTube.
- Writing in another area's folder.

## Loop contract
Follow the loop described in `LOOP.md` at the repository root: **Mission** → **Discover** → **Plan** → **Build** → **Validate** → **Document** → **Report**. If `LOOP.md` is missing, say so in your report and follow these steps anyway.

## Acceptance criteria
- [ ] Dry-run evidence on the current heads is committed under evidence/integration/ with each check's status.
- [ ] The contract on main names Daniel, eleven_v4, the 20,000-credit cap owned by media, 34 scenes and the Fable branch.
- [ ] npm run check passes on main; CI and Pages green after push; live check passes.
- [ ] Loop report validates with loop0.
- [ ] Real use: the product used the way its user will use it (not only through tests that call the code directly), with screenshots or transcripts in the devlog; what is handed to the user to use (a link, a command, a password) is tried exactly as it is written to them; if that cannot run here, the check is `not_run`, carried over and named in the summary.
- [ ] This mission is saved as `loops/006-mission.md` and the report as `loops/006-report.json`.
- [ ] The project documents listed in `LOOP.md` and their diagrams are updated wherever this loop changed what they describe.
- [ ] If the devlog standard is on: `devlog/loop-006.html` tells this loop and is linked from `devlog/index.html`.

## Risks and unknowns
- Paid takes generated on words the owner has not approved line by line.
- Design copies drift from draft 3.
- Fable deck lands late; timing must be re-run on it.

## Honest reporting
The honest reporting rules in `LOOP.md` apply: a test is `passed` only if you ran it and saw it pass; anything not executed is `not_run`. Only the user accepts a loop.

## Report
Write `loops/006-report.json` (format in `LOOP.md`), starting from these values, then give the user a short summary. Do not add a status or acceptance field.

```json
{
  "schemaVersion": "loop0.report/1",
  "projectId": "rattle-lab",
  "loopId": "loop-006"
}
```
