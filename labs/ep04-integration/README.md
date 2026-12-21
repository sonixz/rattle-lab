# EP04 · An external decision engine behind a fail-closed contract

> 2026-12-21 · episode lab, area media (temporary technical assignment) · status **draft** · No Rattle program was compiled, run or proved here. The only engine that runs is EP02's Python engine, and it says so.

A program that enforces file permissions (EP03's MCP server, for example) should not care which engine decides, but it must never be talked into an allow by an engine that is missing, slow, crashed or lying. This lab puts EP02's decision rule behind a process boundary and a stable contract, [`rattle-lab.decision/1`](CONTRACT.md), and an adapter that turns every failure into **deny**.

| Check                                                                 | Status                                                                                     |
| --------------------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| EP02's 32 shared cases through the adapter and the reference engine   | **measured**, [evidence](../../evidence/ep04/2026-12-21-run.md)                            |
| 120 seeded requests, adapter versus EP02's `decide()` called directly | **measured**, same evidence                                                                |
| EP02's 6 invalid policies: every request denied                       | **measured**, same evidence                                                                |
| Timeout, crash, invalid output, missing program, wrong identity: deny | **measured**, same evidence; the full attack list is [EP05](../ep05-adversarial/README.md) |
| A Rattle engine                                                       | `not_run`: none exists ([slot](backends/rattle/README.md))                                 |

## The pieces

```mermaid
---
title: One decision through the EP04 adapter
---
flowchart LR
  caller["Caller, e.g. EP03 MCP server"] -->|"decide(principal, action, path)"| adapter["Adapter: check request"]
  adapter -->|"refused"| deny1["deny: request-invalid"]
  adapter -->|"one JSON line, stdin"| engine["Engine process, own group, empty env"]
  engine -->|"one JSON line, stdout, exit 0"| check["Adapter: check answer"]
  engine -.->|"timeout, crash, too much"| deny2["deny: engine-timeout, engine-crashed, engine-invalid-output"]
  check -->|"well formed, right id and identity"| result["allow or deny, with EP02's reason"]
  check -->|"anything else"| deny3["deny: engine-invalid-output"]
```

_Scope: one request, from the caller to its answer. Last reviewed: 2026-12-21._ Every arrow that is not the happy path ends in deny. Left out: the policy file, which the engine reads at start, and the registry that names the engines.

| Path                                                       | What                                                                                                            |
| ---------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| [`CONTRACT.md`](CONTRACT.md), [`contract/`](contract/)     | the contract in words, and JSON Schemas for the request and the response                                        |
| [`adapter/decision_engine.py`](adapter/decision_engine.py) | `DecisionEngine.decide()`, `open_engine(key, policy)`, `registry()`; standard library only                      |
| [`adapter/cli.py`](adapter/cli.py)                         | runs an EP02 cases file through any registered engine, prints EP02's line format                                |
| [`backends/reference_ep02.py`](backends/reference_ep02.py) | the reference engine: EP02's `authz.py` imported unchanged, identity `ep02-python-reference`, `"rattle": false` |
| [`backends/rattle/README.md`](backends/rattle/README.md)   | the Rattle slot: no program; every request is denied with `engine-unavailable`                                  |
| [`tests/`](tests/)                                         | conformance (EP02 vectors), fail-closed basics, registry; `tests/engines/scripted.py` misbehaves on purpose     |

## Run

Needs Python 3.10 or later and a POSIX system (Linux, macOS); nothing is installed or downloaded.

```sh
cd labs/ep04-integration
python3 -I -m unittest discover -s tests -v          # 15 tests, about 15 s
python3 -I adapter/cli.py --policy ../../experiments/ep02-file-authz/vectors/policy.tsv \
  --cases ../../experiments/ep02-file-authz/vectors/cases.tsv --check   # EP02's line format, exit 0
EP04_ENGINE=rattle python3 -I -m unittest discover -s tests   # fails, on purpose: the slot is empty
```

From the repository root, `node scripts/check-episode-labs.mjs --run --only ep04-integration` runs the same tests under the [episode lab contract](../../docs/contracts/episode-labs.md).

## Using it from EP03

EP03's server decides in one place (`_decide(engine_action, path)` calling `authz.decide`). The swap is one call:

```python
# sketch, not compiled or checked
from decision_engine import open_engine
engine = open_engine("reference-ep02", policy_path)          # once, at start
result = engine.decide(principal, engine_action, path)       # per tool call
effect, reason = result.decision, result.reason              # same values as authz.decide, plus adapter reasons
if not result.allowed: ...                                   # refuse the tool call
```

`result.reason` can also be one of the five adapter reasons (`request-invalid`, `engine-unavailable`, `engine-timeout`, `engine-crashed`, `engine-invalid-output`); EP03's audit schema should accept them. See the [handoff](HANDOFF.md).

## Limits

- **Not Rattle, not a proof.** The reference engine is EP02's Python program. The contract carries an engine identity so that a reference engine cannot be taken for a Rattle one by mistake, but an identity is a claim, not authentication, and nothing here checks a proof.
- **Correctness comes from the vectors**, not from the adapter: the adapter checks the shape of an answer, and only EP02's shared cases check that the answer is right.
- **One process per request.** About 0.1 to 0.5 s per decision on the maintainer host (WSL, repository on a Windows drive); these times show that a run happened and are not a benchmark. A long-running engine is not in `/1`.
- **POSIX only**: process groups and non-blocking pipes. Windows is not supported.
- **The caller's storage is outside the contract**: case-insensitive disks, percent-decoding after the decision and symbolic links can turn a correct deny into a wrong allow (EP05 findings F1 and F2, [CONTRACT](CONTRACT.md#guarantees-the-caller-still-owes)).
