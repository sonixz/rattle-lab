# Blockers register

> One register for every blocker the integrator tracks, from loop 007 (2026-12-21) on. Each row says what blocks, who unblocks it, and the evidence for its state. **Open** blocks; **fixed on branch** is done but not yet checked by the area that owns the fact or merged; **closed** is done and checked. Ids from [episode 1's contract](ep01-long.md#blockers-loop-006a-2026-12-20) are kept.

## In two minutes

- **Episode 1:** the content blockers F1–F4 are fixed on the branches, and the four-branch dry-run exits 0 for the first time ([evidence](../evidence/integration/2026-12-21-dry-run-loop-007.md)). What is left is human: editorial reads design's ten claim resolutions (F5), and the owner listens and watches (F6). After that come the owner's decisions and the merge loop.
- **Episode 2:** nothing is blocked yet that costs money. The Rattle part has no run (E1), and the subject change must be confirmed against the pilot plan (E4).
- **Site and blog:** merging to `main` publishes, so blog work waits on the plan's decisions (P1–P4).

## Episode 1 · factual

| #   | Blocker                                                                                                  | State               | Evidence                                                                                                                                               | Who unblocks                     |
| --- | -------------------------------------------------------------------------------------------------------- | ------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------- |
| F1  | Takes v05, v26, v27 said draft 3's old words                                                             | **closed**          | media `421b374`: retaken from `ca95bdb`, 462 credits; the dry-run's media suite 43 of 43                                                               | —                                |
| F2  | s09 caption dropped v05's "by default"                                                                   | **fixed on branch** | Fable `1a22e7c`: "Fail to prove it, and the build fails, by default."; `tests/claims.spec.mjs`                                                         | editorial reads                  |
| F3  | s28 caption listed the trusted base as complete                                                          | **fixed on branch** | Fable `1a22e7c`: "…which includes its kernel, the Rust toolchain, and a few libraries."                                                                | editorial reads                  |
| F4  | Editorial's s24 and s27 captions were missing                                                            | **fixed on branch** | Fable `1a22e7c`; the cinematic deck passes 62 of 62 in the dry-run (56 of 58 in loop 006a)                                                             | editorial reads                  |
| F5  | Sentences written by design carry claims of their own (s09, s12, s14, s16, s20, s22, s28, s30, s31, s32) | **open**            | Fable's `HANDOFF.md` table and `on-screen-claims.json` settle each one; two are choices (s09 joins v08 and v05; s16 keeps an invented value, labelled) | editorial reviews, owner decides |
| F6  | Nobody has heard the takes or watched the film with sound                                                | **open**            | media's `HANDOFF.md`: "AnTT" is held 0.8–0.9 s in v09, v10, v16; "Loop Zero", "gibibytes", "Russell" unheard                                           | owner                            |
| F7  | One frame of 20,671 differed between two captures (s26, frame 171)                                       | **open**, minor     | Fable `evidence/2026-12-20-capture-twice.txt`: 2 of 14 passes of s26 had one odd frame                                                                 | media, at the final render       |

## Episode 1 · merge and push

| #   | Blocker                                                                                                                   | State              | Evidence                                                                                                          | Who unblocks           |
| --- | ------------------------------------------------------------------------------------------------------------------------- | ------------------ | ----------------------------------------------------------------------------------------------------------------- | ---------------------- |
| M1  | Not every `HANDOFF.md` says ready to merge                                                                                | **open**           | media and Fable: ready from their side, after F5/F6; editorial: "Not ready" (2026-12-20); design: no `HANDOFF.md` | editorial, design      |
| M2  | The dry-run must exit 0 after the fixes                                                                                   | **closed** for now | [exit 0 on 2026-12-21](../evidence/integration/2026-12-21-dry-run-loop-007.md); rerun at merge time               | integrator, at merge   |
| M3  | D26 (narration records in `studio/media/narration/<episode>/`) and D27 (frozen pilot deck) wait for the owner             | **open**           | [DECISIONS](../DECISIONS.md)                                                                                      | owner                  |
| M4  | CI runs only the root checks; the area suites and FFmpeg join it in the merge loop (D23)                                  | **open**           | [`ci.yml`](../.github/workflows/ci.yml)                                                                           | integrator, merge loop |
| M5  | No push by the owner's rule (D24). Merging makes 8.1 MB of PNG files public (5.3 MB from design, 2.4 MB from Fable)       | **open**           | [audit](../evidence/audit/2026-12-21-branches-and-deliverables.md#branches)                                       | owner, per branch      |
| M6  | Old Fable session `f11a19f1` and its empty branch are still open                                                          | **open**           | audit, sessions table                                                                                             | owner may close them   |
| M7  | The design branch moves while others test it (`a2c3623` → `348105c` during the dry-run) and now holds editorial's commits | **open**, process  | audit, branches table                                                                                             | design, integrator     |

## Episode 2

| #   | Blocker                                                                                                   | State           | Evidence                                                             | Who unblocks                   |
| --- | --------------------------------------------------------------------------------------------------------- | --------------- | -------------------------------------------------------------------- | ------------------------------ |
| E1  | No Rattle program has been built or run by the lab: the Rattle part can only quote upstream               | **open**        | [STATUS](../STATUS.md); preflight `not_ready`                        | owner (host and approval), G3  |
| E2  | Upstream states no Python interoperability; the episode must not imply one                                | **open**, rule  | [source quotes](../evidence/ep02/2026-12-21-source-quotes.md) U8, U9 | editorial, in the script       |
| E3  | No Python or Rust run of the episode's example is recorded                                                | **open**        | none yet; gate G2 of the [roadmap](ep02-roadmap.md#gates)            | integrator or editorial (free) |
| E4  | The pilot plan's episode 2 is "Briefing the Contractor"; the owner now names episode 2 Python/Rust/Rattle | **open**        | [pilot plan](episodes-pilot.md), D28                                 | owner                          |
| E5  | No credit cap for episode 2                                                                               | **open**        | owner's directive of 2026-12-21: no audio generation                 | owner, gate G6                 |
| E6  | The Python and Rust pages quoted are current versions, not pinned                                         | **open**, minor | source quotes, Limits                                                | editorial records the versions |

## Site and blog

| #   | Blocker                                                                                  | State          | Evidence                                        | Who unblocks                    |
| --- | ---------------------------------------------------------------------------------------- | -------------- | ----------------------------------------------- | ------------------------------- |
| P1  | Merging to `main` publishes the site: the Pages workflow deploys on every push to `main` | **open**, rule | [`pages.yml`](../.github/workflows/pages.yml)   | owner approves each publication |
| P2  | Editorial and design were both asked for site work; `public/` belongs to the integrator  | **open**       | [ownership](integration.md#who-owns-what), D29  | owner                           |
| P3  | No blog structure exists in `public/`                                                    | **open**       | audit, deliverables table                       | integrator, after P2            |
| P4  | No video host is chosen; no video may be published                                       | **open**       | owner's directives of 2026-12-20 and 2026-12-21 | owner                           |

## How this register is kept

The integrator updates it at each loop and cites the commit or the evidence file for every state change. An area that fixes a blocker says so in its `HANDOFF.md`; the integrator moves the row to "fixed on branch", and to "closed" once the owning area or the owner has checked it.
