# Episode 2 roadmap · Python, Rust, Rattle

> 2026-12-21 · loop 007 · **Proposed.** The owner set the subject ("feuille de route EP02 Python/Rust/Rattle", 2026-12-21). Everything else here (question, outline, gates, order) is a proposal until the owner decides. Editorial owns the words, design the slides, media the sound; this page is the integrator's plan that ties them together.

## In two minutes

- **The question (proposed):** the same mistake, an integer that overflows or a type that is wrong, written in Python, in Rust and in Rattle. _When_ does each one catch it: never, while the program runs, or before it is built?
- **For whom:** the architect who does not program, as in episode 1 (editorial's series bible, on its unpushed branch, and the [pilot plan](episodes-pilot.md)).
- **What can be said today** comes from text only: upstream Rattle at the pin, the Python documentation, the Rust Reference. The quotes and the commands that fetched them are in [`evidence/ep02/2026-12-21-source-quotes.md`](../evidence/ep02/2026-12-21-source-quotes.md).
- **What cannot be said:** no Rattle program has been built or run by this lab (the maintainer host fails the preflight, [STATUS](../STATUS.md)). Upstream states no Python interoperability. No speed claim.
- **Nothing is produced yet**: no script, no deck, no voice, no film. No credits are authorized for episode 2.

## What exists and what does not (2026-12-21)

| Item                                                           | Where                                                                                       | State                                                                        |
| -------------------------------------------------------------- | ------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| Rust and Rattle side by side, operator by operator             | [Lab 08](../labs/08-rust-comparison/README.md), on `main`                                   | **Exists**, `outlined`: lesson text from upstream's guide, no run            |
| Fair-comparison rules (pre-register, same semantics, raw data) | [Lab 08 · Comparing fairly](../labs/08-rust-comparison/README.md#comparing-fairly)          | **Exists**                                                                   |
| Source quotes for Python, Rust, Rattle                         | [`evidence/ep02/`](../evidence/ep02/2026-12-21-source-quotes.md)                            | **Exists** (this loop): fetched text, nothing run                            |
| Any Python material in the lab                                 | none before this loop (`grep -ri python` finds only the tooling ADR)                        | **Not done**                                                                 |
| Python and Rust runs of the same mistake                       | none                                                                                        | **Not done** (`planned`, gate G2: free and local)                            |
| A Rattle build of the same program                             | none: no Rattle toolchain on the maintainer host                                            | **Not done**, blocked (needs a host that passes the preflight and the owner) |
| Episode 2 article, text deck and script                        | editorial and design were asked on 2026-12-21; nothing committed when this page was written | **Not done** (in progress on their branches, unpushed)                       |
| Voice, film                                                    | none; not authorized                                                                        | **Not done**, out of scope until the owner says go                           |

## Fact base

Established means quoted from a source in [`evidence/ep02/`](../evidence/ep02/2026-12-21-source-quotes.md). The ids (U, P, R) are that file's.

| Claim the episode may make                                                                                | Status          | Source |
| --------------------------------------------------------------------------------------------------------- | --------------- | ------ |
| Rattle is a Rust-like language; its syntax, type system, MIR and standard library follow Rust's           | established     | U1, U2 |
| In plain Rattle, building a crate verifies it, and the build fails unless every proof checks              | established     | U4     |
| A build can skip proofs (`proved = False`, `--unproved`), and then Rattle makes no guarantees             | established     | U5     |
| In Rattle's Rust dialect, overflows and out-of-bounds indices panic, as in Rust                           | established     | U6     |
| A Rust-dialect proof shows the program is safe; it may still panic, run forever or print the wrong answer | established     | U7     |
| Rust integer operators panic on overflow in debug builds; other builds may panic or wrap                  | established     | R1, R2 |
| Python integers have unlimited precision: the overflow mistake does not exist there                       | established     | P2     |
| The Python runtime does not enforce type annotations                                                      | established     | P1     |
| Rattle aims for debug builds ten times faster than Rust                                                   | upstream's goal | U3     |

**Must not be said** (no source, or the source says otherwise):

- that Rattle can call Python, or Python Rattle: upstream's only Python mention is Python running on its x86 processor model (U8); interop with other ecosystems is an open question that does not name Python (U9);
- that Rattle is faster than Rust, or any number about speed (U3 is a goal; [Lab 08](../labs/08-rust-comparison/README.md) forbids numbers without a published method);
- that the lab has built or run a Rattle program, or that a proof was checked by the lab (only AnTT's two fixtures were, in Loop 003);
- that a Rust-dialect proof means the program is correct (U7).

## Episode outline (sketch for editorial, not a script)

1. **The mistake.** One small rule an architect understands: a counter that must not go past its maximum, or a field that must hold a number.
2. **Python.** Integers have no maximum (P2), and a type note is not checked when the program runs (P1). The mistake changes shape: it is found by tests or by users.
3. **Rust.** The same counter panics in a debug build and may wrap in a release build (R1, R2). Caught while running, if the right build runs.
4. **Rattle.** The same operation is a proof obligation: the build fails until someone shows it cannot overflow (U4, [Lab 08](../labs/08-rust-comparison/README.md)). The Rust dialect behaves like Rust (U6) and proves safety, not correctness (U7).
5. **What it costs and what it does not prove.** Skipping proofs removes the guarantee (U5). The speed goal is a goal (U3). Episode 1's limit still holds: the lab has not built Rattle.

Shown on screen: quoted text with its source, drawn diagrams, and, after gate G2, real Python and Rust output. Rattle output only after gate G3.

## Gates

```mermaid
---
title: Episode 2 gates, from subject to publication
---
flowchart TD
  g0["G0 · Owner confirms subject and question"] --> g1["G1 · Editorial: script draft, claims register, fact check"]
  g1 --> g2["G2 · Python and Rust runs recorded in evidence (free, local)"]
  g2 --> g4["G4 · Design: text deck on the EP01 system, claims test"]
  g3["G3 · Rattle run on a host that passes the preflight (optional)"] -.-> g4
  g4 --> g5["G5 · Owner approves the words"]
  g5 --> g6["G6 · Owner authorizes credits; media narrates"]
  g6 --> g7["G7 · Film, dry-run exits 0, owner watches"]
  g7 --> g8["G8 · Owner approves publication"]
```

_Scope: episode 2 from subject to publication. Last reviewed: 2026-12-21._ Gates G0 to G5 cost nothing and produce text, tests and evidence. G3 is dotted: without a Rattle host, the Rattle part stays quoted from upstream and says so on screen. G6 to G8 are where money and publication start, and each needs the owner's explicit go. Left out: the order of work inside each area.

| Gate | Who                           | Done when                                                                                                                     |
| ---- | ----------------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| G0   | owner                         | subject, audience and question confirmed; decides whether episode 2 replaces pilot 2 "Briefing the Contractor" (D28)          |
| G1   | editorial                     | script, `claims.md` with every claim tied to a U, P or R id or to new evidence, fact check recorded                           |
| G2   | integrator or editorial       | the same small program in Python and Rust, run locally; versions, commands and raw output in `evidence/ep02/`                 |
| G3   | owner, then integrator        | optional; a host passes the preflight and the owner approves a Rattle bootstrap (Loop 003's AnTT build does not count)        |
| G4   | design                        | a text deck reusing the EP01 design system (no copy of it), every on-screen claim traced as in EP01's `on-screen-claims.json` |
| G5   | owner                         | words approved, as for episode 1 on 2026-12-20                                                                                |
| G6   | owner, then media             | a credit cap is given; media alone spends it                                                                                  |
| G7   | media, Fable or design, owner | film rendered from recorded takes, the dry-run exits 0, the owner has watched with sound                                      |
| G8   | owner                         | publication approved (site, video host); nothing is published before                                                          |

## Risks

- **The Python part drifts into general knowledge.** Every sentence about Python cites P1, P2 or a new quote with the page version recorded.
- **Comparing unlike things.** Python's unlimited integers and Rust's fixed-width ones are different programs. The episode compares _when a mistake is caught_, not speed or quality, as Lab 08 requires.
- **The Rattle part has no run.** Said on screen, as in episode 1.
- **Two areas write the same site.** Editorial and design were both asked for site work on 2026-12-21; `public/` is the integrator's. See the [Pages and blog plan](pages-blog-plan.md).

## Related

- [Blockers register](blockers.md): episode 2 items are E1 to E6.
- [Pages and blog plan](pages-blog-plan.md): where the episode 2 article goes.
- [Episode 1 contract](ep01-long.md): the pipeline episode 2 reuses.
