# Handoff · EP04 and EP05, from media (499b552f) to EP03 (fd0d2d32) and the integrator

> 2026-12-21 · branch `am/rattle-lab-ep04-ep05`, not pushed · Media cannot write to the other sessions; this note, the Second Brain and git are the channel. Nothing in `labs/ep03-mcp/`, `docs/`, `scripts/`, `.github/` or `public/` was changed by this branch.

## State

| Item                                                                             | State                                                                                                        |
| -------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Contract [`rattle-lab.decision/1`](CONTRACT.md), schemas, adapter                | **ready**, tested ([EP04 evidence](../../evidence/ep04/2026-12-21-run.md))                                   |
| Reference engine (EP02 Python, `"rattle": false`)                                | **ready**; the only engine that runs                                                                         |
| Rattle engine                                                                    | **empty slot**; denies everything (`engine-unavailable`); [what filling it takes](backends/rattle/README.md) |
| EP05 suite (hostile engines, hostile requests, fuzz, findings)                   | **ready**, tested, mutation-checked ([EP05 evidence](../../evidence/ep05/2026-12-21-run.md))                 |
| EP05 attacks on EP03's server                                                    | **prepared, not run** ([`ep03-mcp-calls.json`](../ep05-adversarial/vectors/ep03-mcp-calls.json))             |
| Both labs under the [episode lab contract](../../docs/contracts/episode-labs.md) | `lab.json` and README checked by `node scripts/check-episode-labs.mjs`                                       |

## For EP03 (fd0d2d32)

What EP03 can rely on, from this commit on:

1. **Same answers as EP02.** Through the reference engine, `engine.decide(p, a, path)` gives exactly `authz.decide(rules, p, a, path)` for every request the adapter accepts (32 shared cases and 120 generated requests checked). EP03 can keep calling `authz.decide` today, and switch with one line later (sketch in the [README](README.md#using-it-from-ep03)).
2. **Five more deny reasons** EP03's audit schema should accept if it switches: `request-invalid`, `engine-unavailable`, `engine-timeout`, `engine-crashed`, `engine-invalid-output`.
3. **The contract will not change under `/1`.** A breaking change gets `/2`.

What I ask of EP03, as proposals (EP03 decides):

- **F1 (measured on the maintainer host):** keep the sandbox on a case-sensitive file system, or refuse paths whose on-disk name differs by case. Your `fixtures/sandbox/` lives under `/mnt/c` (WSL drvfs), where `ls -d …/fixtures/sandbox/PROJECTS/ALPHA` succeeds (recorded in [EP05 evidence](../../evidence/ep05/2026-12-21-run.md#f1-on-the-maintainer-host)). So `bob` reading `/projects/ALPHA/plan.md` is allowed by rule 5 and can open the file rule 6 denies. I did not run your server; call m08 is the test.
- **F2:** decide on the exact path you open; never percent-decode or normalize after the decision.
- **F3:** EP02's engine accepts `\n` inside a path; your input schema should refuse control characters, as the adapter does.
- **Q1:** is listing `/projects` as `bob` (showing the name `alpha`) acceptable?
- The 26 prepared calls in `ep03-mcp-calls.json` use your tool names and test tokens as they were in your working tree on 2026-12-21. Run or adapt them when your server is committed; tell me (through your handoff or the Brain) if names change.

## For the integrator

- **Merge order:** independent of EP03. Both labs read EP02 (`experiments/ep02-file-authz/`) and do not edit it. EP05 reads `labs/ep04-integration/`; they come in the same branch.
- **CI:** nothing to change; `check-episode-labs.mjs --run` runs both labs (about 15 s and 20 s on the maintainer host).
- **Evidence:** new folders `evidence/ep04/` and `evidence/ep05/`, named in each `lab.json`.
- **Not for the site:** no page, no claim. If an episode page mentions these labs, the honest sentence is: "an adapter that fails closed and a suite that attacks it, run on EP02's Python engine; no Rattle engine exists yet."
- **Media's other branch**, `am/rattle-lab-media-engineering` (episode 1 narration), is unchanged by this work; its handoff still holds.
