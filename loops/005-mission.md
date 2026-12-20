# Loop 005 — Integrate the studio for a 10–12 minute episode 1 · Rattle Lab

> Mission rendered by loop0 · 2026-12-20 · save as `loops/005-mission.md` before building
> Project: `rattle-lab` · Loop: `loop-005` · Repository: existing — inspect before changing · Size: medium

## Objective
Make the expanded episode 1 (10–12 minutes, about 30 compositions) buildable by three parallel sessions without collisions: reconcile the studio branches and their contracts into one documented contract on main, prove with a repeatable read-only dry-run that the branches merge and pass every check, record the evidence, and report the push, merge and session blockers. No video published, no paid call.

## Request (user’s words)
> Coordinate expanded 10–12 minute episode with editorial 1293ec9a, Fable design f11a19f1 and media 499b552f. Reconcile existing studio branches and contracts, prepare integration checks and evidence; do not publish video or spend. Report any branch push approval or merge blockers.

## Decisions
### Confirmed by the user — requirements
- **Episode length:** Episode 1 expands to 10–12 minutes, about 30 compositions, English documentary — Owner directive to editorial, Fable design and media, 2026-12-19

### Proposed — recommendations, not confirmed; you may revisit them with a stated reason
- **Fable deck path:** The cinematic deck lives in studio/design/episodes/ep01-cinematic/ on its own branch, built on the studio-design foundation; the 16-scene deck is kept, not overwritten
- **Copied inputs:** After merge, design reads editorial's files directly; until then a hash check flags drift
- **CI:** Studio area tests join CI when the branches merge

## Carried over — not finished
These items were not completed according to the previous report. They are not done.

- Owner review of Loops 001 to 004
- Voice choice by ear, approved words and budget before episode takes
- Rattle compiler bootstrap blocked (32 GiB)
- Real phone measurement not_run
- AnTT full fixture gate not_run

## Scope
- Read the state of sessions 1293ec9a (editorial), f11a19f1 (Fable design), 499b552f (media) and of the four studio branches, without writing to sessions or branches
- Repeatable dry-run script: temporary worktree from main, merge editorial, design, media in order, root check, each area's tests, drift of copied inputs, secrets and privacy scans; nothing pushed
- Evidence of the dry-run in evidence/integration/
- One contract for the long episode 1: ids, folders and owners (including the Fable deck), timing, voice, takes, checks, credit estimate from the account facts media measured
- Reconcile narration-production.md with media's measured account facts; update integration, pilot plan, decisions, status, changelog, roadmap, devlog; report

## Out of scope
- Pushing or merging any studio branch (owner approval)
- Writing into a session or into another area's folder
- Any paid ElevenLabs call, any render published, YouTube
- Restarting or reconfiguring another session

## Loop contract
Follow the loop described in `LOOP.md` at the repository root: **Mission** → **Discover** → **Plan** → **Build** → **Validate** → **Document** → **Report**. If `LOOP.md` is missing, say so in your report and follow these steps anyway.

## Acceptance criteria
- [ ] The dry-run script runs from main and leaves every branch and the main worktree unchanged
- [ ] Evidence records each check's command and result for the merged tree
- [ ] The long-episode contract names an owner and a path for every file the three sessions exchange, and how the Fable deck coexists with the existing design deck
- [ ] Credit estimate for the 10–12 minute narration with ceiling and measured rate
- [ ] Blockers listed: pushes, merges, the Fable session's model, handoffs
- [ ] npm run check passes on main; gitleaks and privacy grep clean
- [ ] No paid call; nothing published beyond docs on the site's repository
- [ ] Real use: the product used the way its user will use it (not only through tests that call the code directly), with screenshots or transcripts in the devlog; what is handed to the user to use (a link, a command, a password) is tried exactly as it is written to them; if that cannot run here, the check is `not_run`, carried over and named in the summary.
- [ ] This mission is saved as `loops/005-mission.md` and the report as `loops/005-report.json`.
- [ ] The project documents listed in `LOOP.md` and their diagrams are updated wherever this loop changed what they describe.
- [ ] If the devlog standard is on: `devlog/loop-005.html` tells this loop and is linked from `devlog/index.html`.

## Risks and unknowns
- Editorial's expansion changes every scene id and invalidates the 16-scene deck, cues and media manifest
- Pushing a branch publishes its drafts: the repository is public
- The Fable session cannot start: its model id is refused

## Honest reporting
The honest reporting rules in `LOOP.md` apply: a test is `passed` only if you ran it and saw it pass; anything not executed is `not_run`. Only the user accepts a loop.

## Report
Write `loops/005-report.json` (format in `LOOP.md`), starting from these values, then give the user a short summary. Do not add a status or acceptance field.

```json
{
  "schemaVersion": "loop0.report/1",
  "projectId": "rattle-lab",
  "loopId": "loop-005"
}
```
