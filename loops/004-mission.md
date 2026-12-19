# Loop 004 — Pilot narration readiness with ElevenLabs v4 · Rattle Lab

> Mission rendered by loop0 · 2026-12-19 · save as `loops/004-mission.md` before building
> Project: `rattle-lab` · Loop: `loop-004` · Repository: existing — inspect before changing · Size: small

## Objective
Make the 5-episode pilot ready for real ElevenLabs v4 narration without spending: verify the v4 model ID, status, capabilities and price against official sources (and the account when access exists), check the credential setup without exposing any secret, prepare episode 1 for production narration with scene timing, write the shared narration contract the editorial and media branches follow, and report estimated credits, voice options and missing access before any paid call.

## Request (user’s words)
> Owner directive: no placeholder narration for the pilot. Use our existing Loop0 ElevenLabs and video-production expertise, target ElevenLabs V4 as requested by owner; verify exact model ID, availability, capabilities and pricing against official sources/account, do not invent or silently substitute. Prepare production-quality narration and coordinated scene timing. Check existing secure credential configuration without exposing secrets. Report estimated credits, voice options and any missing access before paid generation; no YouTube publication. Coordinate via shared documented contracts.

## Decisions
### Confirmed by the user — requirements
- **Narration:** No placeholder narration for the pilot; target ElevenLabs eleven_v4 — Owner directive 2026-12-19
- **Substitution:** No silent substitution of model; any change is the owner's — Owner directive

### Proposed — recommendations, not confirmed; you may revisit them with a stated reason
- **Takes in git:** Generated audio stays out of git; take records (no key) are committed — Paid assets with plan-dependent rights in a public repo
- **Timing:** Takes made with timestamps; scene durations re-fitted from measured times — Expert measured the same cost as a plain take

## Carried over — not finished
These items were not completed according to the previous report. They are not done.

- Owner review of Loops 001 to 003
- Rattle compiler bootstrap blocked (32 GiB)
- Studio integration: no branch handed off
- Real phone measurement not_run
- AnTT full fixture gate not_run

## Scope
- Verify eleven_v4 facts against ElevenLabs' official pages and the Loop0 elevenlabs expert; record every conflict and every fact that only the account can settle
- Credential check by presence only: session environment, dotenvx files by name, which projects' code reads the key; never read or print a value
- docs/narration-production.md: verified facts, credential status, voice options and audition procedure, v4 settings, pronunciation list, episode 1 block plan and timing table, credit estimate, missing access, owner gates
- Shared contract between editorial (approved words), narration (takes, records, timing) and media (assembly), including discrepancies found in the media branch's ElevenLabs adapter
- Update the pilot plan, integration notes, decisions, status, changelog, devlog; report

## Out of scope
- Any paid ElevenLabs call (voice takes, auditions through the API, music, effects)
- Creating, copying or reading a key, or using another project's key without the owner's go
- Editing the studio branches (their owners apply the contract)
- Publishing any audio or video; YouTube
- Substituting another model (eleven_v4_turbo, multilingual v2) for eleven_v4

## Loop contract
Follow the loop described in `LOOP.md` at the repository root: **Mission** → **Discover** → **Plan** → **Build** → **Validate** → **Document** → **Report**. If `LOOP.md` is missing, say so in your report and follow these steps anyway.

## Acceptance criteria
- [ ] Each v4 fact in the doc has an official source URL and date, or is marked as needing the account
- [ ] Credential status is stated without any secret appearing in files, logs or chat
- [ ] Credit estimate for episode 1 and the pilot, with method, upper bound and measured-rate figure
- [ ] Episode 1 timing table computed from the editorial manifest and spoken copy
- [ ] The narration contract names who writes which file and the take record fields
- [ ] npm run check passes; gitleaks and the privacy grep are clean
- [ ] No paid call was made
- [ ] Real use: the product used the way its user will use it (not only through tests that call the code directly), with screenshots or transcripts in the devlog; what is handed to the user to use (a link, a command, a password) is tried exactly as it is written to them; if that cannot run here, the check is `not_run`, carried over and named in the summary.
- [ ] This mission is saved as `loops/004-mission.md` and the report as `loops/004-report.json`.
- [ ] The project documents listed in `LOOP.md` and their diagrams are updated wherever this loop changed what they describe.
- [ ] If the devlog standard is on: `devlog/loop-004.html` tells this loop and is linked from `devlog/index.html`.

## Risks and unknowns
- Official pages disagree on v4's request limit (10,000 vs 100,000 characters)
- v4 may be preview on the account; only GET /v1/models settles it
- Voice settings accepted by v4 differ between the expert and the generic API schema

## Honest reporting
The honest reporting rules in `LOOP.md` apply: a test is `passed` only if you ran it and saw it pass; anything not executed is `not_run`. Only the user accepts a loop.

## Report
Write `loops/004-report.json` (format in `LOOP.md`), starting from these values, then give the user a short summary. Do not add a status or acceptance field.

```json
{
  "schemaVersion": "loop0.report/1",
  "projectId": "rattle-lab",
  "loopId": "loop-004"
}
```
