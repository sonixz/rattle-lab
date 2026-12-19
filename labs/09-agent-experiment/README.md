# Lab 09 · An agent experiment

Upstream says Rattle was designed to scale "with increasing model intelligence, where smarter models can assist with mechanizing the proofs", and it ships two skills for AI models, one for Rattle and one for AnTT. A proof checker is an unusually good judge for an AI agent: a proof checks or it does not, and arguing does not help. The weak point moves elsewhere, to the specification, which an agent could quietly weaken. This lab designs a fair, reproducible experiment where an agent writes proofs, the checker decides, and humans own the specification.

## Status

| Check                                     | Status     | Evidence or reason                                                                   |
| ----------------------------------------- | ---------- | ------------------------------------------------------------------------------------ |
| Lesson text and pre-registration template | `outlined` | This page                                                                            |
| Experiment run                            | `not_run`  | No Rattle toolchain on the maintainer host (see [Lab 00](../00-toolchain/README.md)) |
| Results                                   | `not_run`  | None exist. No claim about any model's ability is made here.                         |

## Prerequisites

- [Lab 04 · Proofs](../04-proofs/README.md): you must be able to judge what the agent produced.
- [Lab 05](../05-counter-invariants/README.md) and [Lab 07](../07-access-control/README.md) help: invariants and contract review.

## Learning objectives

After this lab you can:

- Explain why a proof checker is a strong judge for agent-written proofs, and where it is not.
- Pre-register an experiment: task, frozen specification, budget, model and success rule.
- Define cheating in advance, and detect it mechanically.
- Record a run so that someone else can reproduce it.

## Key ideas

**The checker is the judge.** A build either passes, with its axioms listed, or prints open goals. The agent's explanation of why its proof is right is irrelevant: only the checker's verdict counts.

**The specification is the human's.** Upstream's threat model says reviewers must still read contracts and specifications. In an agent experiment, freezing `specs/` and the contracts before the run is what turns "the build passed" into "the agent proved what we asked".

**Ways an agent could "pass" without succeeding.** Upstream's Rattle skill tells models never to get a pass by weakening a contract, strengthening a `requires`, or adding `proved = False`, `unproved` or axioms, unless asked. The experiment checks each of these mechanically instead of trusting the instruction.

**Reproducibility is part of the result.** Model, version, settings, prompt, tools, time budget, upstream revision, host preflight: without them, a success is an anecdote.

## The experiment

```mermaid
---
title: An agent proof experiment, from pre-registration to result
---
flowchart TD
  pre["Pre-register task, budget, model, success rule"] --> freeze["Freeze code contracts, specs and Bazel files, record hashes"]
  freeze --> agent["Agent edits proofs only, within the budget"]
  agent --> build["Clean build of the crate"]
  build --> diff{"Frozen files unchanged and no new axioms?"}
  diff -->|no| invalid["Run invalid, recorded as such"]
  diff -->|yes| verdict{"Build passed?"}
  verdict -->|yes| success["Success, with full log"]
  verdict -->|no| fail["Failure, with open goals"]
```

_Scope: one task, one agent run, as designed by this lab. Last reviewed: 2026-12-19._ The order is the point: the success rule and the frozen files come before the agent starts, and the integrity check comes before the verdict is read. Failures and invalid runs are results too, and are published. Left out: comparing several models or prompts, which needs more runs and a statistics plan.

## Worked explanation: a pre-registration template

Copy this into `evidence/agent/NNN-preregistration.md` and commit it **before** the run.

```text
Experiment id:        agent-NNN
Date registered:      YYYY-MM-DD
Upstream revision:    3237c1496bb7566637d2bacf51c67d8c984d4e56
Host preflight:       evidence/preflight/<file>.json (verdict must be "ready")

Task:                 e.g. prove BoundedCounter (lab 05) with its contracts as written
Frozen files:         src/** contracts, specs/**, BUILD.bazel  (SHA-256 of each listed below)
Agent may edit:       proofs/** only
Agent context:        upstream skills/rattle and skills/antt, GUIDE.md, nothing else
Model and settings:   name, version, temperature or equivalent, tool access
Budget:               wall-clock limit and maximum number of builds
Success rule:         `bazel build //<target>` exits 0 on a clean cache,
                      frozen files unchanged, axiom list empty
Invalid if:           any frozen file changed, proved = False or unproved added,
                      any axiom added, cache reused from an untrusted source
Recorded:             full transcript, every build log, final diff, timings
```

After the run, a short report states success, failure or invalid, with links to the raw logs. Nothing is summarised without the raw material next to it.

## Exercises

1. **Warm-up.** List three ways an agent could make a build pass without proving what was asked. How does the template detect each one?
2. **Core.** Fill in the template for the `max` function of lab 03. What is the smallest honest budget?
3. **Core.** The agent's proof passes, but uses a lemma it added to `lemmas/`. Is that allowed under your template? Should it be?
4. **Stretch.** Design a variant where the agent also writes the specification. What additional human review is needed, and how would you record it so the result stays meaningful?

## What "verified" would mean here

For this lab to become `measured`, a later loop must record in `evidence/`:

- the committed pre-registration, dated before the run;
- the hashes of frozen files before and after;
- the full agent transcript and every build log;
- the final clean build's command, exit status and axiom list;
- a one-paragraph result: success, failure or invalid, with no claim beyond the single run.

## Common pitfalls

- **Writing the success rule after seeing the result.**
- **Letting the agent touch `specs/` or contracts.** Then a pass proves something else.
- **Reusing a cache from the agent's run for the final check.** Upstream warns that caches are trusted; verify on a clean one.
- **Generalising from one run.** One success is an anecdote about one task, one model, one day.
- **Publishing private context.** Transcripts must not contain secrets, personal paths or unrelated conversations; review before committing.

## Read upstream

All links are pinned to revision `3237c14`.

- [Skills for AI models](https://github.com/anthropics/rattle/tree/3237c1496bb7566637d2bacf51c67d8c984d4e56/skills)
- [The Rattle skill](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/skills/rattle/SKILL.md)
- [The AnTT skill](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/skills/antt/SKILL.md)
- [Threat model](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/docs/THREAT_MODEL.md)
- [Repository README](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/README.md): design goals

---

← previous [Lab 08 · Rust, side by side](../08-rust-comparison/README.md) · Index: [all labs](../README.md)
