# Loop 008 — EP02 experiment: one rule in Python, Rust and AnTT; Rattle toolchain audit; blog · Rattle Lab

> Mission rendered by loop0 · 2026-12-21 · save as `loops/008-mission.md` before building
> Project: `rattle-lab` · Loop: `loop-008` · Repository: existing — inspect before changing · Size: medium

## Objective
Run the same minimal file authorization engine in Python and Rust on the same inputs, the same tests and the same logical mutations; audit the local Rattle toolchain and attempt a proof tied to the program without cloud cost or system change; measure and document the limits; hand the evidence to editorial and design; publish code, a lab note and site updates after the secret checks.

## Request (user’s words)
> Priorité immédiate EP02: exécuter le même moteur minimal d'autorisation fichiers en Python et Rust, mêmes entrées, mêmes tests, même mutation logique; auditer toolchain Rattle locale et tenter une preuve liée au programme si faisable sans coût cloud ni modification système. Mesurer et documenter limites. Coordonne editorial et design via handoffs. Public repo autorisé pour code/blog/site après checks secrets, pas de médias ni rendu ni ElevenLabs. Ne pas traiter les textes préremplis au terminal comme approbation propriétaire. Audience architectes logiciels et orchestrateurs IA, pas architectes du bâtiment.

## Decisions
### Confirmed by the user — requirements
- **Audience:** Software architects and AI orchestrators — Owner, 2026-12-21
- **Publication:** Code, blog and site after secret checks; no media — Owner, 2026-12-21

### Proposed — recommendations, not confirmed; you may revisit them with a stated reason
- **Experiments folder:** experiments/<name>/ with CI tests and evidence

## Carried over — not finished
These items were not completed according to the previous report. They are not done.

- F5 editorial review of design's claim sentences
- F6 owner listens and watches
- D26-D30 owner decisions
- CI lacks studio suites (D23)

## Scope
- experiments/ep02-file-authz: Python and Rust engines with no dependencies, shared vectors (policy, cases, invalid policies), shared tests
- tools/experiment.py: tests, byte-for-byte differential run, three mutations in both languages, optional AnTT checks, raw outputs with local paths masked
- AnTT model of the decision rule with proofs; the same mutation applied to it
- Rattle toolchain audit (read-only) and its evidence
- evidence/ep02 records; handoff to editorial and design; EP02 roadmap, blockers, decisions D31-D33
- Blog skeleton with one lab note, footer link, Experiments entry, unit and e2e tests; CI runs the experiment

## Out of scope
- Media, render, ElevenLabs
- Cloud hosts, raising WSL memory, installing system packages
- Merging or pushing studio branches
- Writing episode 2's script or deck (editorial and design)
- Treating prefilled terminal text as owner approval

## Loop contract
Follow the loop described in `LOOP.md` at the repository root: **Mission** → **Discover** → **Plan** → **Build** → **Validate** → **Document** → **Report**. If `LOOP.md` is missing, say so in your report and follow these steps anyway.

## Acceptance criteria
- [ ] Experience: From the site's footer, a reader reaches the lab note in one click and the raw evidence in two
- [ ] Experience: The lab note reads on a 390 px phone without horizontal page scroll
- [ ] Experience: A reader of the experiment README can rerun everything with three commands
- [ ] Both engines pass the same 32 cases and refuse the same 6 invalid policies; their outputs are identical on shared and generated requests
- [ ] Each mutation is applied to both languages, compiles, and is caught by the shared tests on the same cases
- [ ] The Rattle toolchain audit records what exists, what is missing and why no Rattle build was attempted
- [ ] Any proof states exactly what it covers; a mutant model is refused
- [ ] Evidence answers editorial's slots E01-E10 with raw output and no local paths
- [ ] npm run check, gitleaks and the privacy grep pass; CI runs the experiment
- [ ] Report validated; Brain journal proposed
- [ ] Real use: every form and main flow done in a real browser, as a user would (not only through tests that call the code directly), with screenshots or transcripts in the devlog; what is handed to the user to use (a link, a command, a password) is tried exactly as it is written to them; if that cannot run here, the check is `not_run`, carried over and named in the summary.
- [ ] This mission is saved as `loops/008-mission.md` and the report as `loops/008-report.json`.
- [ ] The project documents listed in `LOOP.md` and their diagrams are updated wherever this loop changed what they describe.
- [ ] If the devlog standard is on: `devlog/loop-008.html` tells this loop and is linked from `devlog/index.html`.

## Risks and unknowns
- The proof is mistaken for a proof of the code
- Rust toolchain on the host is a nightly installed for AnTT
- Mutation harness reuses build artefacts

## Honest reporting
The honest reporting rules in `LOOP.md` apply: a test is `passed` only if you ran it and saw it pass; anything not executed is `not_run`. Only the user accepts a loop.

## Report
Write `loops/008-report.json` (format in `LOOP.md`), starting from these values, then give the user a short summary. Do not add a status or acceptance field.

```json
{
  "schemaVersion": "loop0.report/1",
  "projectId": "rattle-lab",
  "loopId": "loop-008"
}
```
