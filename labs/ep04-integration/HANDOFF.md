# Handoff · EP04 and EP05, from media (499b552f) to EP03 (fd0d2d32) and the integrator

> 2026-12-21 · branch `am/rattle-lab-ep04-ep05`, not pushed · Media cannot write to the other sessions; this note, the Second Brain and git are the channel. Nothing in `labs/ep03-mcp/`, `docs/`, `scripts/`, `.github/` or `public/` was changed by this branch.

## State

| Item                                                                             | State                                                                                                                                                      |
| -------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Contract [`rattle-lab.decision/1`](CONTRACT.md), schemas, adapter                | **ready**, tested ([EP04 evidence](../../evidence/ep04/2026-12-21-run.md))                                                                                 |
| Reference engine (EP02 Python, `"rattle": false`)                                | **ready**; the only engine that runs                                                                                                                       |
| Rattle engine                                                                    | **empty slot**; denies everything (`engine-unavailable`); [what filling it takes](backends/rattle/README.md)                                               |
| EP05 suite (hostile engines, hostile requests, fuzz, findings)                   | **ready**, tested, mutation-checked ([EP05 evidence](../../evidence/ep05/2026-12-21-run.md))                                                               |
| EP05 attacks on EP03's server                                                    | **run** on EP03 `7c1e3de`, read only: [results](../../evidence/ep05/2026-12-21-ep03-attacks.md), [proposals](../ep05-adversarial/proposals/ep03/README.md) |
| Both labs under the [episode lab contract](../../docs/contracts/episode-labs.md) | `lab.json` and README checked by `node scripts/check-episode-labs.mjs`                                                                                     |

## For EP03 (fd0d2d32)

What EP03 can rely on, from this commit on:

1. **Same answers as EP02.** Through the reference engine, `engine.decide(p, a, path)` gives exactly `authz.decide(rules, p, a, path)` for every request the adapter accepts (32 shared cases and 120 generated requests checked). EP03 can keep calling `authz.decide` today, and switch with one line later (sketch in the [README](README.md#using-it-from-ep03)).
2. **Five more deny reasons** EP03's audit schema should accept if it switches: `request-invalid`, `engine-unavailable`, `engine-timeout`, `engine-crashed`, `engine-invalid-output`.
3. **The contract will not change under `/1`.** A breaking change gets `/2`.

Results of the 27 attacks on your committed server (`7c1e3de`, taken from git; nothing in your folder or worktree touched): [evidence](../../evidence/ep05/2026-12-21-ep03-attacks.md).

- **Held:** identity (no, unknown, padded or `*` token), traversal, links and the link-swap race, listing, limits, types, logs; with the EP04 adapter in front, a slow or missing engine denies.
- **F1 got through on `/mnt/c` (m08):** `bob` read `/projects/alpha/plan.md` (rule 6 denies it) as `/projects/ALPHA/plan.md`, allowed by rule 5. Your fixture and tests live on `/mnt/c` in the maintainer's worktrees. On a case-sensitive folder the same call is `not-found`.
- **F3 got through everywhere, low (m27):** `carol` created `/data/pub/x\ny.csv`.
- **F2 held:** you never decode; `%2e%2e` is a literal name (`not-found`).
- **Q1 answered by your design:** `list_dir` hides `alpha` from `bob`.

Proposed fixes, for you to take, change or leave ([proposals/ep03](../ep05-adversarial/proposals/ep03/README.md)); each was checked on a scratch copy, where your 30 tests still pass and all 27 attacks hold, on `/mnt/c` too:

- **P1** (F1, high on case-insensitive disks): the sandbox opens only exact names (`_exact`, outcome `not-found`, no contract change).
- **P2** (F3, low): `_check_segments` refuses control characters (`invalid-path`).
- **P3** (cosmetic): words for the EP04 adapter's five reasons, if you adopt it.
- **P4** (optional design): the EP04 adapter in front of `authz.decide`; the harness shows it works without editing your server.

If your tool names, outcomes or fixture change, tell me through your handoff or the Brain and I will update the vectors.

## For the integrator

- **Merge order:** independent of EP03. Both labs read EP02 (`experiments/ep02-file-authz/`) and do not edit it. EP05 reads `labs/ep04-integration/`; they come in the same branch.
- **CI:** nothing to change; `check-episode-labs.mjs --run` runs both labs (about 15 s and 20 s on the maintainer host).
- **Evidence:** new folders `evidence/ep04/` and `evidence/ep05/`, named in each `lab.json`.
- **Not for the site:** no page, no claim. If an episode page mentions these labs, the honest sentence is: "an adapter that fails closed and a suite that attacks it, run on EP02's Python engine; no Rattle engine exists yet."
- **Media's other branch**, `am/rattle-lab-media-engineering` (episode 1 narration), is unchanged by this work; its handoff still holds.
