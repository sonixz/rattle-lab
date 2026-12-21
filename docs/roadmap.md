# Roadmap

A proposal, in order. Each loop starts only when the owner says go and ends with a report the owner accepts or sends back. The ordered, detailed list of what is left is [BACKLOG.md](../BACKLOG.md); where things stand is [STATUS.md](../STATUS.md).

```mermaid
---
title: Proposed loop sequence
---
flowchart LR
  l1["Loop 001: foundation, delivered for review"] --> l2["Loop 002: site live, build options, integration"]
  l2 --> l2b["Loop 003: short site, AnTT built, episode pilot plan"]
  l2b --> l2c["Loop 004: pilot narration plan, ElevenLabs v4, no spending"]
  l2c --> l2d["Loop 005: studio contract and merge dry-run, long episode 1"]
  l2d --> l2e["Loop 006: episode 1 in production, local integration"]
  l2e --> l2f["Loop 006a: integration rerun on narration, deck and fact check"]
  l2f --> l2g["Loop 007: audit, episode 2 roadmap, blockers register, blog plan"]
  l2g --> l2h["Loop 008: EP02 experiment in Python, Rust and AnTT; blog"]
  l2h --> l2i["Loop 009: simpler site, episode lab contract"]
  l2i --> l3["Next: first Rattle build, needs 32 GiB host"]
  l3 --> l4["Later loops: labs 01 to 05 checked"]
  l4 --> l5["Later: labs 06 to 09"]
```

_Scope: the next loops as proposed after Loop 002. Last reviewed: 2026-12-21._ Loops 001 to 009 are delivered and wait for the owner's acceptance. Studio work (design, editorial, media) runs in parallel on its own branches; see [integration](integration.md). Loop 003 is blocked until a host passes the preflight and the owner approves a multi-hour bootstrap. Order after Loop 003 may change with what the first build teaches.

| Loop  | Goal                                                                                                                          | Status                     | Depends on                                   |
| ----- | ----------------------------------------------------------------------------------------------------------------------------- | -------------------------- | -------------------------------------------- |
| 001   | Educational foundation and toolchain feasibility                                                                              | delivered, awaiting review | —                                            |
| 002   | GitHub Pages live and checked; build options researched; integration rules                                                    | delivered, awaiting review | — ([runbook](pages-runbook.md))              |
| 003   | Short public site; AnTT-only build and first checks; 5-episode pilot plan                                                     | delivered, awaiting review | —                                            |
| 004   | Pilot narration readiness: ElevenLabs v4 verified, contract, estimate; no paid call                                           | delivered, awaiting review | —                                            |
| 005   | Studio contract for a 10–12 minute episode 1; merge dry-run and evidence; no spending                                         | delivered, awaiting review | —                                            |
| 006   | Episode 1 in production (Daniel, cap 20,000 credits, media only); local integration                                           | delivered, awaiting review | —                                            |
| 006a  | Integration rerun after narration, cinematic deck and fact check; factual and merge blockers                                  | delivered, awaiting review | —                                            |
| 007   | Audit of branches and deliverables; episode 2 roadmap; blockers register; Pages and blog plan                                 | delivered, awaiting review | —                                            |
| 008   | EP02 experiment: one engine in Python and Rust, same tests and mutations; AnTT proof of a model; Rattle toolchain audit; blog | delivered, awaiting review | —                                            |
| 009   | Simpler public site (preview), EP02 deck handoff, episode lab contract                                                        | delivered, awaiting review | —                                            |
| next  | Bootstrap the Rattle compiler on an adequate host; compile lab 01; record the verdict                                         | blocked                    | a host per [build options](build-options.md) |
| next  | Episodes pilot: episode 1 through the three owner gates; nothing published                                                    | planned                    | [narration gates](narration-production.md)   |
| later | Labs 01–05 as working crates, each build accepted by the checker and recorded                                                 | planned                    | the Rattle build                             |
| later | Labs 06–07 (original), lab 08 with a published comparison method, lab 09 pre-registered                                       | planned                    | labs 01–05                                   |

What will not happen without a decision: changing other remote settings, starting a bootstrap, spending money, publishing a video, or publishing any benchmark.
