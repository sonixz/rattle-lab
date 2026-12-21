# The Rattle engine slot (empty)

> **Not built.** No Rattle program exists in this lab. Nothing here was compiled, run or proved.

The adapter's registry has an entry `rattle` with the identity `rattle-file-authz`, `"rattle": true`, and **no command**. Every request sent to it is denied with `engine-unavailable`, and a test checks that (`tests/test_registry.py`). The slot exists so that the contract, the tests and EP03's server can be written against a Rattle engine before one exists, without pretending one does.

## Why it is empty

The Rattle compiler is not on the maintainer host and none is prebuilt; upstream's bootstrap needs 32 GiB of memory, and the host has 15.5 GiB. See the [toolchain audit](../../../../evidence/ep02/2026-12-21-rattle-toolchain-audit.md). A bootstrap needs a passing preflight and the owner's approval (`CLAUDE.md`).

## What filling it would take

1. A host that passes `scripts/preflight.sh`, and the owner's go for a bootstrap.
2. A Rattle crate implementing EP02's rule (the AnTT model in `experiments/ep02-file-authz/antt/` covers step 4 only), built **without** `--unproved`, so that the build fails unless every proof checks.
3. A thin executable that speaks [`rattle-lab.decision/1`](../../CONTRACT.md), and gives its identity as `rattle-file-authz` and `"rattle": true`.
4. The conformance tests run against it: `EP04_ENGINE=rattle python3 -m unittest` must pass on EP02's 32 cases, and the EP05 suite must pass.
5. Evidence recorded: the build log showing proofs checked, versions, the commands and their output.

Until all five exist, nothing in this lab or in EP03 may say that a decision came from Rattle, or that one was proved.
