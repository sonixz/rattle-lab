# Roadmap

A proposal, in order. Each loop starts only when the owner says go and ends with a report the owner accepts or sends back. The ordered, detailed list of what is left is [BACKLOG.md](../BACKLOG.md); where things stand is [STATUS.md](../STATUS.md).

```mermaid
---
title: Proposed loop sequence
---
flowchart LR
  l1["Loop 001: foundation, delivered for review"] --> l2["Loop 002: publish the site"]
  l2 --> l3["Loop 003: first real build, needs 32 GiB host"]
  l3 --> l4["Loops 004 to 008: labs 01 to 05 checked"]
  l4 --> l5["Later: labs 06 to 09"]
```

_Scope: the next loops as proposed after Loop 001. Last reviewed: 2026-12-19._ Only Loop 001 is done. Loop 003 is blocked until a host passes the preflight and the owner approves a multi-hour bootstrap. Order after Loop 003 may change with what the first build teaches.

| Loop    | Goal                                                                                    | Status                     | Depends on                                   |
| ------- | --------------------------------------------------------------------------------------- | -------------------------- | -------------------------------------------- |
| 001     | Educational foundation and toolchain feasibility                                        | delivered, awaiting review | —                                            |
| 002     | Activate GitHub Pages, verify the live site on desktop and phone                        | planned                    | owner approval ([runbook](pages-runbook.md)) |
| 003     | Bootstrap the toolchain on an adequate host; compile lab 01; record the verdict         | blocked                    | a host with 32 GiB RAM, approval             |
| 004–008 | Labs 01–05 as working crates, each build accepted by the checker and recorded           | planned                    | Loop 003                                     |
| later   | Labs 06–07 (original), lab 08 with a published comparison method, lab 09 pre-registered | planned                    | labs 01–05                                   |

What will not happen without a decision: deploying the site, changing remote settings, starting a bootstrap, or publishing any benchmark.
