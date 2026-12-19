# Methodology: evidence first

A lab about proofs should not make claims it cannot back. This page says how Rattle Lab decides what to write, what counts as a result, and how work is organised.

## The rules

1. **A claim needs a command, its output and a revision.** If one is missing, the claim is a plan and is labelled as one.
2. **"Verified" is reserved.** A proof is called verified only when its checker ran, accepted it, and the run is recorded in `evidence/` with the upstream revision. Loop 001 claims no verified proof.
3. **Upstream figures stay upstream's.** Build times, memory needs, performance goals and benchmarks reported by upstream are quoted as upstream's, never as our measurement.
4. **`not_run` is a result.** A check that could not run is reported with its reason and carried to the next loop.
5. **Pin everything.** Links to upstream point at revision `3237c14…` ([pin](../evidence/upstream-pin.md)), so a lesson does not change under its reader.
6. **Four kinds of claim stay separate:** tests (ran and passed), proofs (checker accepted), trusted assumptions (no proof covers them), plans.
7. **Code is labelled.** A snippet is either _quoted from upstream_ (with the file) or a _sketch, not compiled or checked_. Nothing in Loop 001 is labelled as compiled.
8. **No private data.** Evidence holds hardware facts and tool versions, never user names, home paths, tokens or session content.

## Statuses

```mermaid
---
title: Status of a lab or a check
---
stateDiagram-v2
  [*] --> planned
  planned --> outlined: lesson written
  outlined --> not_run: tried, could not run
  not_run --> blocked: needs resource or approval
  blocked --> outlined: blocker removed
  not_run --> outlined: retried later
  outlined --> measured: ran, output recorded
  measured --> measured: re-run on a new pin
```

_Scope: any lab or check in this repository. Last reviewed: 2026-12-19._ Work moves right only with evidence. `blocked` is reached from `not_run` when the reason is a missing resource or approval (today: a host with 32 GiB of memory). The diagram leaves out `verified`, which applies to an individual proof, not a lab.

| Status     | Meaning                               | Needs                                    |
| ---------- | ------------------------------------- | ---------------------------------------- |
| `measured` | Ran in this lab                       | command, output, revision in `evidence/` |
| `outlined` | Lesson written; nothing executed here | the lab README                           |
| `planned`  | On the roadmap; not written in depth  | an entry in `BACKLOG.md`                 |
| `not_run`  | A check that could not run            | the reason, carried to the next loop     |
| `blocked`  | Cannot go further without a change    | what would unblock it                    |

## Loops

Work happens in numbered **loops** using the [loop0](../LOOP.md) method. One loop is one mission:

```mermaid
---
title: One loop
---
flowchart LR
  m["Mission saved in loops/"] --> d["Discover"]
  d --> p["Plan"]
  p --> b["Build"]
  b --> v["Validate: tests and real browser"]
  v --> doc["Document: docs, devlog"]
  doc --> r["Report: loops/NNN-report.json"]
  r --> o{"Owner accepts?"}
  o -->|"yes"| next["Next loop"]
  o -->|"no"| m
```

_Scope: every loop of this project. Last reviewed: 2026-12-19._ The mission is saved before any building and never edited afterwards; deviations go in the report. The report is checked by loop0's `validate_report` for consistency (for example "passed" without evidence). Only the owner accepts a loop; an agent never does.

## Reviewing a claim

When you read a result in this lab, ask:

1. Which command produced it? Is it in `evidence/` or a loop report?
2. Against which upstream revision?
3. Is it our measurement or upstream's statement?
4. What does it rely on that nobody proved (the trusted base)?

If any answer is missing, please open an issue. That is the most useful contribution there is.
