# Audit · branches and deliverables (2026-12-21)

Read-only audit by the integrator, loop 007, 2026-12-21 around 14:00Z. Nothing was merged, pushed, generated or rendered. "Exists" means a file seen in git or on disk; "measured" means a check with its output recorded; "not done" means no file.

## Commands

```sh
git fetch --all --prune
git branch -a -vv; git worktree list
git log --format='%h %ad %s' --date=iso-strict -8 <branch>
git rev-list --count main..<branch>; git rev-list --count <branch>..main
git diff --name-only main...<branch>; git diff --numstat main...<branch>   # binary files: "-"
git ls-remote --heads origin
git -C <worktree> status --short
ls -la <takes folder>/ep01-narration/audio/; find <worktrees> -name '*.mp4'   # sizes only, no file opened
node scripts/check-live.mjs https://sonixz.github.io/rattle-lab/
gh run list --limit 4
```

Plus `read_screen` and `session_status` of the four studio sessions (read only), and their `HANDOFF.md` at the branch heads.

## Branches

On GitHub only `main` exists (`git ls-remote --heads origin`): **no studio branch is pushed**. Every worktree was clean (no uncommitted change) at the time of the audit.

| Branch                                  | Head (date, local)                          | Ahead / behind `main` | Files vs `main` | Binary files added    | `HANDOFF.md` says                                                                                                                                         |
| --------------------------------------- | ------------------------------------------- | --------------------- | --------------- | --------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `main`                                  | `5e74f5d` (2026-12-20)                      | —                     | —               | —                     | CI 50627657760 and Pages 50627657823 green; 35 of 35 live URLs answer 200                                                                                 |
| `am/rattle-lab-editorial-education`     | `ca95bdb` (2026-12-20 07:27)                | 7 / 2                 | 39              | 0                     | "Not ready to merge"; words approved by the owner (loop-005e)                                                                                             |
| `am/rattle-lab-studio-design`           | `348105c` (2026-12-21 09:12), was `a2c3623` | 4 / 0                 | 123             | 38 PNG, 5.3 MB        | no `HANDOFF.md` at either head; its own work is still loop 002f (2026-12-19)                                                                              |
| `am/rattle-lab-media-engineering`       | `8c2bb4f` (2026-12-20 07:53)                | 11 / 0                | 66              | 2 PNG, 0.3 MB         | "Ready to merge from media's side […] once the owner has listened"                                                                                        |
| `am/rattle-ep01-fable-corrected`        | `0536aa5` (2026-12-20 08:59)                | 32 / 0                | 239             | 49 PNG, 8.1 MB in all | "Ready for the owner to watch. Ready to merge from this area's side, once editorial has read the ten resolutions […] and the owner has watched the film." |
| `am/rattle-ep01-fable-cinematic-design` | `2ac807f` (2026-12-19 17:49)                | 0 / 6                 | 0               | 0                     | none: empty branch of the old Fable session `f11a19f1` (idle)                                                                                             |

The Fable branch contains the other three: of its 49 PNG files, 9 (2.4 MB) are its own devlog images; the rest come from design (5.3 MB) and media.

## Deliverables

| Deliverable                                       | Where                                                                                                         | State                                                                                                                      |
| ------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| Public site, labs, docs, devlog 001–006a          | `main`, <https://sonixz.github.io/rattle-lab/>                                                                | **Exists, measured**: 35 of 35 URLs live                                                                                   |
| EP01 words (34 scenes, 33 lines), fact check      | editorial `ca95bdb`                                                                                           | **Exists**, approved by the owner on 2026-12-20                                                                            |
| EP01 narration, 33 takes, Daniel, `eleven_v4`     | media `421b374` records; audio **outside git** (takes folder, 66 MB WAV)                                      | **Exists, measured** by media: 689.0 s, −14.2 LUFS; 4,381 of 20,000 credits spent. **Not heard by the owner**              |
| EP01 cinematic deck, 34 scenes                    | Fable `1a22e7c`                                                                                               | **Exists, measured**: 62 tests; captions F2–F4 fixed                                                                       |
| EP01 corrected film                               | Fable worktree `build/film-corrected/film.mp4` (52 MB) and a 720p copy (17 MB), **outside git**               | **Exists** as a preview made with media's `render`, 12 of 12 checks. **Not watched by the owner**; final render is media's |
| EP01 16-scene pilot deck                          | design `a2c3623`                                                                                              | **Exists**, frozen as a draft-1 fixture (D27, proposed)                                                                    |
| Four-branch dry-run                               | [`evidence/integration/2026-12-21-dry-run-loop-007.md`](../integration/2026-12-21-dry-run-loop-007.md)        | **Measured**: exit 0                                                                                                       |
| EP02 roadmap, sources                             | [`docs/ep02-roadmap.md`](../../docs/ep02-roadmap.md), [`evidence/ep02/`](../ep02/2026-12-21-source-quotes.md) | **Exists** (this loop): text and quotes only                                                                               |
| EP02 article, text deck, script                   | asked of editorial and design on 2026-12-21                                                                   | **Not done**: nothing committed at the time of the audit                                                                   |
| Blog on the site                                  | none in `public/`                                                                                             | **Not done**; plan in [`docs/pages-blog-plan.md`](../../docs/pages-blog-plan.md)                                           |
| Published video (any host)                        | none                                                                                                          | **Not done**, not authorized                                                                                               |
| Rattle build, any Rattle proof checked by the lab | none                                                                                                          | **Not done**, blocked: the maintainer host fails the preflight                                                             |

## Sessions (read only)

| Session                    | Seen doing (2026-12-21)                                                                                                          |
| -------------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| Editorial `1293ec9a`       | working on the owner's request of 2026-12-21: site content for architects, blog structure, EP02 article, text deck and script    |
| Design `fd0d2d32`          | working on the owner's request of 2026-12-21: Pages site and HTML deck templates coherent with EP01; merged `main` and editorial |
| Media `499b552f`           | idle; a queued prompt asks it to render the film once Fable commits the rebuilt cues (they are committed, `0536aa5`)             |
| Fable corrected `69a57453` | idle, loop 006c done; waiting for the owner to watch and editorial to read its table                                             |
| Old Fable `f11a19f1`       | idle ("stopped (interrupted?)"), empty branch                                                                                    |

## Limits

- Sizes and durations of files outside git are taken from `ls` and from the areas' own records; this audit opened no audio or video file.
- The design branch moved during the audit (`a2c3623` → `348105c`); the table gives both.
