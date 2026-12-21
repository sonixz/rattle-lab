# Contract · episode labs (`labs/epNN-<name>/`)

> Version 1.1 (path identity added) · 2026-12-21 · loop 009 · Owner: the integrator. For every area that builds an episode's code: design (`labs/ep03-mcp/`), media (`labs/ep04-integration/`, `labs/ep05-adversarial/`), and any later one. Checked by `node scripts/check-episode-labs.mjs`; tested by `tests/unit/episode-labs.test.mjs`.

## Why

Three branches build episode code at the same time. If each one edits `.github/workflows/ci.yml`, every merge conflicts. Instead, each lab describes itself in one file, and **one CI step runs every lab**. A lab that meets this contract merges without touching CI, the site or another area's folder.

## The folder

| Path                | Required | What it holds                                                                  |
| ------------------- | -------- | ------------------------------------------------------------------------------ |
| `labs/epNN-<name>/` | yes      | `NN` is the episode number, two digits; `<name>` lowercase, digits and hyphens |
| `lab.json`          | yes      | the manifest below                                                             |
| `README.md`         | yes      | at least a `## Run` and a `## Limits` section                                  |
| anything else       | free     | code, tests, fixtures; no build output, no secret, no home path                |

The curriculum labs (`labs/00-toolchain/` … `labs/09-agent-experiment/`) are not episode labs and are not touched.

## `lab.json`

```json
{
  "schema": "rattle-lab.episode-lab/1",
  "episode": 3,
  "title": "A local MCP server behind a deny-by-default file policy",
  "area": "design",
  "status": "draft",
  "test": ["python3", "-m", "unittest", "discover", "-s", "tests", "-v"],
  "requires": ["python3"],
  "network": false,
  "timeoutSeconds": 120,
  "uses": ["experiments/ep02-file-authz/vectors"],
  "evidence": "evidence/ep03/"
}
```

| Field            | Rule                                                                                                                                                              |
| ---------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `episode`        | equals the folder's `NN`                                                                                                                                          |
| `area`           | `integrator`, `editorial`, `design`, `media` or `fable`                                                                                                           |
| `status`         | `draft`, or `measured` (then `evidence` is required and the evidence file records the command and output)                                                         |
| `test`           | an argv array, run **without a shell** from the lab folder; no absolute or `~` path; never starts with a fetching command (`pip`, `npm`, `npx`, `curl`, `git`, …) |
| `requires`       | the commands that must be on `PATH`, including `test[0]`. CI has `python3` (3.12) and `cargo` (stable)                                                            |
| `network`        | `false`: tests run offline, with only the standard library or code in the repository                                                                              |
| `timeoutSeconds` | 1 to 600                                                                                                                                                          |
| `uses`           | repository paths the lab reads; they must exist                                                                                                                   |
| `evidence`       | where the recorded results live, under `evidence/`                                                                                                                |

## Shared engine and vectors (from episode 2)

- **Read, do not copy,** `experiments/ep02-file-authz/vectors/` (policy, 32 cases, 6 invalid policies) and the engine in `experiments/ep02-file-authz/python/authz.py`. List them in `uses`. If a lab needs its own cases, put them in its own folder with a new name; never edit EP02's files from an episode branch.
- **Engine line format:** one request per case, answered as `id<TAB>decision<TAB>reason`, where `decision` is `allow` or `deny` and `reason` is `allow-rule:N`, `deny-rule:N`, `no-matching-rule`, `invalid-path` or `invalid-action`. Anything else is a fault, and a fault denies (fail closed).
- **An optional SDK** (for example an MCP SDK for an interoperability check) is allowed only outside the CI test: a separate command named in the README, run in a throw-away environment, its result recorded in `evidence/`. The `test` command must pass without it.

## Path identity (F1)

A lab that turns an allowed path into a file operation must operate on **exactly** the object the decision named. On a case-insensitive or normalising file system (a Windows drive under WSL, macOS by default), `/projects/ALPHA` reaches the folder that a deny rule for `/projects/alpha` protects. Each lab that touches files must either check that every opened name is byte-identical to the requested segment (and refuse trailing dots and spaces), or refuse to start on a file system that is not case-sensitive. Measured on EP03's server on 2026-12-21: [evidence](../../evidence/integration/2026-12-21-f1-ep03-case-aliasing.md). CI runs on ext4 and cannot see this; the integrator runs [the probe](../../evidence/integration/2026-12-21-f1-probe/f1_probe.py) under `/mnt/c` before merging such a lab.

## What the integrator does at merge

1. `node scripts/check-episode-labs.mjs --run` on the merged tree (also in the dry-run), labs run one after the other.
2. gitleaks and the privacy grep on the whole tree.
3. The Episodes page gets one or two sentences per episode, from editorial's approved text; no deck or film link before the owner approves it.

## Run

```sh
node scripts/check-episode-labs.mjs          # contract only
node scripts/check-episode-labs.mjs --run    # contract, then every lab's tests
node scripts/check-episode-labs.mjs --run --only ep03-mcp
```
