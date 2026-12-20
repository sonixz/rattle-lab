# Loop 006a — Rerun integration after narration, deck and fact check · Rattle Lab

> Mission rendered by loop0 · 2026-12-20 · save as `loops/006a-mission.md` before building
> Project: `rattle-lab` · Loop: `loop-006a` · Repository: existing — inspect before changing · Size: small

## Objective
Rerun the local integration dry-run on the four studio branches after media's narration, the Fable cinematic deck and editorial's fact-check fixes; propose freezing the 16-scene pilot deck as a test fixture; report the remaining factual and merge blockers. No push of studio branches, no paid call, nothing published.

## Request (user’s words)
> Fable preview exists, media narration done 3919 credits, editorial corrected v05,v26,v27. Media and Fable instructed to coordinate corrections. Rerun local integration when ready, freeze old 16-scene deck as test fixture proposal, no public push. Report remaining factual and merge blockers.

## Decisions
### Proposed — recommendations, not confirmed; you may revisit them with a stated reason
- **16-scene pilot deck:** Frozen as a draft-1 test fixture; the dry-run reports its copies as frozen with --frozen studio/design/episodes/ep01 — Owner asked for this as a proposal on 2026-12-20; design decides inside its folder

## Carried over — not finished
These items were not completed according to the previous report. They are not done.

- Re-run the dry-run once the Fable deck, the fact-check fixes and media's timing.json are committed.
- Design's 16-scene pilot copies draft 1: freeze as a test bed or retire.
- Add studio tests (and FFmpeg) to CI at merge time (D23).
- Count actual credits spent from media's ledger.

## Scope
- Dry-run script: run episode deck test suites and accept --frozen for fixture folders.
- Dry-run on editorial ca95bdb, design a2c3623, media b4621fe, Fable 9041f48 with evidence.
- Cross-check the deck's on-screen words against editorial's corrections and the upstream pin.
- Update contract, integration table, decisions (D27 proposed), status, changelog, devlog.

## Out of scope
- Pushing or merging any studio branch.
- Paid calls.
- Editing another area's folder.

## Loop contract
Follow the loop described in `LOOP.md` at the repository root: **Mission** → **Discover** → **Plan** → **Build** → **Validate** → **Document** → **Report**. If `LOOP.md` is missing, say so in your report and follow these steps anyway.

## Acceptance criteria
- [ ] Dry-run evidence committed under evidence/integration/ with each check's status.
- [ ] Factual and merge blockers listed with owner and source.
- [ ] npm run check passes on main; CI and Pages green; live check passes.
- [ ] Report validates with loop0.
- [ ] Real use: the product used the way its user will use it (not only through tests that call the code directly), with screenshots or transcripts in the devlog; what is handed to the user to use (a link, a command, a password) is tried exactly as it is written to them; if that cannot run here, the check is `not_run`, carried over and named in the summary.
- [ ] This mission is saved as `loops/006a-mission.md` and the report as `loops/006a-report.json`.
- [ ] The project documents listed in `LOOP.md` and their diagrams are updated wherever this loop changed what they describe.
- [ ] If the devlog standard is on: `devlog/loop-006a.html` tells this loop and is linked from `devlog/index.html`.

## Honest reporting
The honest reporting rules in `LOOP.md` apply: a test is `passed` only if you ran it and saw it pass; anything not executed is `not_run`. Only the user accepts a loop.

## Report
Write `loops/006a-report.json` (format in `LOOP.md`), starting from these values, then give the user a short summary. Do not add a status or acceptance field.

```json
{
  "schemaVersion": "loop0.report/1",
  "projectId": "rattle-lab",
  "loopId": "loop-006a"
}
```
