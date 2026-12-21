# Loop 007 — Audit, episode 2 roadmap, blockers register, Pages and blog plan · Rattle Lab

> Mission rendered by loop0 · 2026-12-21 · save as `loops/007-mission.md` before building
> Project: `rattle-lab` · Loop: `loop-007` · Repository: existing — inspect before changing · Size: medium

## Objective
Give the owner a true picture of every studio branch and deliverable (existing versus not done), one register of factual and merge blockers with evidence, a source-backed roadmap for episode 2 (Python, Rust, Rattle) and a plan for adding a blog to the GitHub Pages site, without merging, pushing studio branches, generating audio, rendering or publishing video.

## Request (user’s words)
> Nouvelle priorité Rattle Lab: audite l'état réel des branches et des livrables, sans merger ni publier de vidéo. Prépare une feuille de route EP02 Python/Rust/Rattle, un registre des blocages factuels et un plan d'intégration GitHub Pages/blog dans le dépôt public. Ne lance aucune génération audio ni montage. Distingue travaux existants et non réalisés, consigne au Second Brain. Fournis un rapport avec fichiers et tests.

## Decisions
### Proposed — recommendations, not confirmed; you may revisit them with a stated reason
- **Episode 2 subject:** Python, Rust, Rattle; takes pilot slot 2 — Subject is the owner's; the slot change is a proposal
- **Who writes public/:** Only the integrator, porting approved area work
- **Blog place:** Static /blog/, linked from Watch and the footer; nav unchanged

## Carried over — not finished
These items were not completed according to the previous report. They are not done.

- F5 editorial review of design's claim sentences
- F6 owner listens and watches
- D26 and D27 owner decisions
- CI lacks the studio suites (D23)

## Scope
- Read-only audit of the five studio branches, their HANDOFF files, worktrees, sessions and outside-git deliverables (sizes only)
- Rerun the four-branch integration dry-run in a temporary worktree (changes no branch)
- docs/blockers.md: one register (episode 1 factual and merge, episode 2, site and blog) with state and evidence
- docs/ep02-roadmap.md and evidence/ep02 source quotes (upstream at the pin, Python docs, Rust Reference)
- docs/pages-blog-plan.md: layout, flow, tests, order of work; decisions D28-D30 proposed
- Update STATUS, CHANGELOG, roadmap, integration, DECISIONS, public roadmap page, devlog; Brain journal

## Out of scope
- Merging or pushing any studio branch
- Any ElevenLabs call, audio generation, video capture, render or edit
- Publishing a video or a blog article
- Writing the EP02 script, article or deck (editorial and design own them)
- Writing to the studio sessions

## Loop contract
Follow the loop described in `LOOP.md` at the repository root: **Mission** → **Discover** → **Plan** → **Build** → **Validate** → **Document** → **Report**. If `LOOP.md` is missing, say so in your report and follow these steps anyway.

## Acceptance criteria
- [ ] Audit file lists every branch with head, ahead/behind, pushed state, handoff words and binary sizes, and every deliverable marked exists, measured or not done
- [ ] Dry-run recorded with its command and counts; branch heads before and after noted
- [ ] Blockers register gives each blocker a state, evidence and who unblocks it
- [ ] EP02 roadmap ties every allowed claim to a quoted source and lists what must not be said
- [ ] Pages and blog plan states that a push to main publishes, and names the tests to add
- [ ] npm run check passes; gitleaks and the privacy grep are clean
- [ ] Report validated by validate_report; Brain journal proposed
- [ ] Real use: every form and main flow done in a real browser, as a user would (not only through tests that call the code directly), with screenshots or transcripts in the devlog; what is handed to the user to use (a link, a command, a password) is tried exactly as it is written to them; if that cannot run here, the check is `not_run`, carried over and named in the summary.
- [ ] This mission is saved as `loops/007-mission.md` and the report as `loops/007-report.json`.
- [ ] The project documents listed in `LOOP.md` and their diagrams are updated wherever this loop changed what they describe.
- [ ] If the devlog standard is on: `devlog/loop-007.html` tells this loop and is linked from `devlog/index.html`.

## Risks and unknowns
- Studio branches move during the audit
- EP02 claims about Python drift into unsourced general knowledge
- Editorial and design both write site files

## Honest reporting
The honest reporting rules in `LOOP.md` apply: a test is `passed` only if you ran it and saw it pass; anything not executed is `not_run`. Only the user accepts a loop.

## Report
Write `loops/007-report.json` (format in `LOOP.md`), starting from these values, then give the user a short summary. Do not add a status or acceptance field.

```json
{
  "schemaVersion": "loop0.report/1",
  "projectId": "rattle-lab",
  "loopId": "loop-007"
}
```
