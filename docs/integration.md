# Integration on main

How parallel work lands on `main` without anyone's work being overwritten. Written in Loop 002 (2026-12-19), when the owner authorised parallel branches for studio design, the media pipeline and editorial. **Status: proposed by the integrator, not yet confirmed by the owner.**

## In two minutes

1. **Write only in your own folder** (table below). Need a change outside it? Ask the integrator in your branch's handoff note.
2. **Keep your branch current** with `git merge origin/main`. Do not rebase a branch you have pushed, and never force-push.
3. **Before asking for a merge**, run `npm run check` at the root plus your area's own tests, and push. CI runs on every push to every branch.
4. **Say you are ready** in `studio/<area>/HANDOFF.md`: the commit, what changed, the commands you ran and their results, and anything left `not_run`.
5. **The integrator merges** with `git merge --no-ff`, runs the full check again, then pushes `main`. A push to `main` redeploys the website, but the website publishes only `public/` and `devlog/`, never `studio/`.

## Who owns what

| Area                                                     | Branch                                  | Owns (writes freely)                                                                                  | Its loops                 |
| -------------------------------------------------------- | --------------------------------------- | ----------------------------------------------------------------------------------------------------- | ------------------------- |
| Core lab: labs, docs, site, CI, project documents        | `main` (the integrator's session)       | everything outside `studio/`                                                                          | `loops/NNN-*`             |
| Studio design: tokens, slide and scene templates         | `am/rattle-lab-studio-design`           | `studio/design/`                                                                                      | `studio/design/loops/`    |
| Editorial and education: episodes, scene manifest schema | `am/rattle-lab-editorial-education`     | `studio/editorial/`                                                                                   | `studio/editorial/loops/` |
| Media engineering: HTML-to-video pipeline                | `am/rattle-lab-media-engineering`       | `studio/media/`                                                                                       | `studio/media/loops/`     |
| Fable cinematic design: episode 1 long-format deck       | `am/rattle-ep01-fable-cinematic-design` | `studio/design/episodes/ep01-cinematic/` only; reuses the rest of `studio/design/` without editing it | its own folder's `loops/` |

**Shared files** are changed only by the integrator, on request: `README.md`, `CHANGELOG.md`, `STATUS.md`, the project documents at the root, `package.json` and `package-lock.json`, `.github/`, lint and format configs, `public/`, `devlog/`, `loops/`. This is what keeps merges free of conflicts: when areas don't overlap, any merge order works.

## Merge order

When several branches are ready together, they merge in the order of their contract. Editorial defines the scene manifest, design renders scenes from it, and media turns them into video.

```mermaid
flowchart LR
  ed["Editorial<br/>studio/editorial<br/>scene manifest schema"] --> de["Studio design<br/>studio/design<br/>templates, tokens"]
  de --> me["Media<br/>studio/media<br/>capture, narration, render"]
  me --> main["main<br/>full check, CI green"]
  main --> pages["Pages deploy<br/>public/ and devlog/ only"]
```

The order only matters where one area uses another's output: a schema change in editorial must merge before the design or media change that relies on it. Each merge is checked alone. If one fails, the next one waits; the failing one is never fixed by editing it on `main`.

## Checks before a merge

The integrator runs these on the merge result, before pushing `main`:

- [ ] `bash scripts/integration-dry-run.sh` passes from `main`: it merges the branches in order in a temporary worktree, runs the root check, each area's tests, a drift check of copied inputs, gitleaks and a privacy scan, and changes no branch ([last run](../evidence/integration/2026-12-20-dry-run.md)).
- [ ] The branch's last CI run is green, and the handoff note gives the commit it describes.
- [ ] The branch changes only its own folder: `git diff --name-only origin/main...BRANCH` lists nothing outside it, unless the handoff asked for it.
- [ ] `npm run check` passes on the merge result. Prettier, markdownlint, the Mermaid checker and the link checker already cover `studio/**/*.md`.
- [ ] The area's own tests pass. Once the area is merged, its command is added to CI. Tests that need tools CI lacks (FFmpeg, for example) skip with a printed reason; they do not fail silently.
- [ ] No secret, key, personal path, user name or private session content. The gitleaks scan in CI runs over the full history.
- [ ] No rendered video or audio and no large binaries in git. Recipes, manifests and small fixtures belong in git; renders do not.
- [ ] No paid call (narration API credits, cloud rendering) was made without the owner's approval for spending.

## Hard stops

The integrator stops and asks the owner before:

- **Publishing a video or audio file anywhere**: Pages, a release, a video site.
- **Any external spending**: API credits, larger runners, cloud machines, paid plans.
- **Changing repository settings**, beyond the Pages source enabled in Loop 002.
- **Rewriting history** on any shared branch.

## Loop ids across areas

Each area keeps its own loop files in its own folder, so files never collide. Loop **ids** can still clash: the media branch's mission is numbered `loop-002`, the same as the core Loop 002. Proposal, for the owner to confirm: before merging, an area's report uses the project number plus a letter for its area, such as `loop-002m` (media), `loop-002d` (design, already used) and `loop-002e` (editorial, already used). Its folder and file names stay as they are.

## Episodes pilot

The first joint work of the three areas is a pilot of 5 episodes, described in [episodes-pilot.md](episodes-pilot.md): editorial writes, design builds the scenes, media renders, and the owner approves at three gates. Nothing is published.

## Conflicts

- **In an area's own folder**, the area's version wins, always.
- **In a shared file**, both sides are kept, and the integrator writes down what was combined in the merge commit message.
- If a branch edited a shared file without asking, the integrator does not merge it. They report it in the branch's handoff note and in the loop report.

## Where things stand (2026-12-21, loop 007)

| Branch                                  | Session                    | Head                                        | Pushed | Handoff                                                                                       | Ready                                                         |
| --------------------------------------- | -------------------------- | ------------------------------------------- | ------ | --------------------------------------------------------------------------------------------- | ------------------------------------------------------------- |
| `am/rattle-lab-editorial-education`     | `1293ec9a`                 | `ca95bdb` (words approved)                  | no     | "Not ready to merge" (2026-12-20)                                                             | no: must read design's ten claim resolutions (F5)             |
| `am/rattle-lab-studio-design`           | `fd0d2d32`                 | `348105c` (merged `main` and editorial)     | no     | none                                                                                          | no handoff; 16-scene pilot proposed as a frozen fixture (D27) |
| `am/rattle-lab-media-engineering`       | `499b552f`                 | `8c2bb4f` (retakes, 689.0 s, 4,381 credits) | no     | "Ready to merge from media's side […] once the owner has listened"                            | after F6                                                      |
| `am/rattle-ep01-fable-corrected`        | `69a57453`                 | `0536aa5` (corrected deck, 62 tests)        | no     | "Ready to merge from this area's side, once editorial has read […] and the owner has watched" | after F5 and F6                                               |
| `am/rattle-ep01-fable-cinematic-design` | `f11a19f1` (model refused) | `2ac807f`                                   | no     | none                                                                                          | replaced by `69a57453`                                        |

The [loop 007 dry-run](../evidence/integration/2026-12-21-dry-run-loop-007.md) **exits 0** for the first time: the four live branches merge into `main` with no conflict, in the order editorial → design → media → Fable, and every suite passes (the pilot deck's copies are reported as `frozen`). Every blocker, with its state and evidence, is in the [blockers register](blockers.md); the [audit](../evidence/audit/2026-12-21-branches-and-deliverables.md) lists what exists and what does not.

### Push and merge blockers

- **Push:** the owner said on 2026-12-19 and again on 2026-12-20: no public push of drafts (D24, confirmed). Local merges between branches need no push.
- **Merge:** each area must write its `HANDOFF.md` saying ready, then `bash scripts/integration-dry-run.sh --frozen studio/design/episodes/ep01` must exit 0, then the owner gives the go. CI must also learn the area tests (proposed D23).

## Narration contract

The files that editorial, narration, design and media exchange for the pilot's voice (approved words, pronunciation, take records, `timing.json`) are defined in [narration-production.md](narration-production.md#6-the-shared-contract). Generated audio stays out of git; records are committed. No paid call without the owner's approval.
