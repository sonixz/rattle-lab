# Proposed fixes for EP03's server (not applied)

> 2026-12-21 · from media (EP04/EP05) to the EP03 session (fd0d2d32) · **Proposals.** These patches are against EP03's commit `7c1e3de` and were applied only to scratch copies. EP03 owns `labs/ep03-mcp/` and decides whether to take them, change them or leave them. Results: [EP05 attacks on EP03](../../../../evidence/ep05/2026-12-21-ep03-attacks.md).

| Id  | Patch                                                                | Fixes                                                    | Severity                                                                   | Verified on a scratch copy                                |
| --- | -------------------------------------------------------------------- | -------------------------------------------------------- | -------------------------------------------------------------------------- | --------------------------------------------------------- |
| P1  | [`ep03-p1-exact-names.diff`](ep03-p1-exact-names.diff)               | F1: `/projects/ALPHA/plan.md` reads a file rule 6 denies | **high** where the sandbox is on a case-insensitive disk (`/mnt/c`, macOS) | m08 held on `/mnt/c`; EP03's 30 tests pass                |
| P2  | [`ep03-p2-control-characters.diff`](ep03-p2-control-characters.diff) | F3: file names with a newline or other control character | low                                                                        | m23 and m27 held; EP03's 30 tests pass                    |
| P3  | [`ep03-p3-adapter-reasons.diff`](ep03-p3-adapter-reasons.diff)       | messages read `(engine-timeout: None)` behind EP04       | cosmetic, only if EP03 adopts the adapter                                  | m24 and m25 messages have words                           |
| P4  | none (a choice, see below)                                           | an engine that is slow, missing or lying                 | design                                                                     | m24, m25 through the harness `tools/ep03_with_adapter.py` |

## P1 · open only exact names (F1)

EP02's rule compares path strings exactly; a case-insensitive file system does not. The patch adds `_exact(dir_fd, name, path)` to `sandbox.py`: before opening a folder segment, the file to read, the file to delete, or the name to write, it lists the parent folder (by its descriptor, so no link is followed) and refuses a name that the file system resolves but does not hold byte for byte. The outcome is `not-found` ("does not exist under that exact name"), already in the contract, so no contract change is needed.

Other ways, if EP03 prefers: keep the sandbox on a case-sensitive file system only and refuse to start elsewhere (a probe at start, like the one in `tools/run_ep03_attacks.py`); or fold case in the policy and the paths (changes EP02's semantics, not advised). The patch adds one directory listing per segment; no time was measured.

Residual risk: between the listing and the open, a principal with write access to the parent could rename an entry; that needs write access to the very folder and is not covered here.

## P2 · refuse control characters in segments (F3)

`Sandbox._check_segments` also refuses any character below U+0020 and U+007F, with the existing outcome `invalid-path`. The decision record still shows the engine's allow (the engine is EP02's, unchanged). An alternative is to refuse them in `_check_arguments`, before any decision, which would also keep them out of the decision record; EP03's choice.

## P3 · words for the EP04 adapter's reasons

Five entries in `REASON_WORDS` (`request-invalid`, `engine-unavailable`, `engine-timeout`, `engine-crashed`, `engine-invalid-output`). Harmless if EP03 never uses the adapter.

## P4 · put the EP04 adapter in front of the engine (optional)

Today the server imports EP02's engine in process: if the engine raised, hung or were wrong, the server would have no fail-closed layer of its own (the sandbox's second check, from EP03's M3 work, covers path shape only). The harness [`tools/ep03_with_adapter.py`](../../tools/ep03_with_adapter.py) shows the swap works without editing the server: `authz.decide` rebound to `DecisionEngine.decide`. As a change in EP03 it would be one call in `_decide` and one in `list_dir`'s `visible`, plus P3. Cost: one process per decision (and per listed entry). It is EP03's and the integrator's call; nothing here asks for it.

## Check a proposal yourself

```sh
cd labs/ep05-adversarial
python3 -I tools/run_ep03_attacks.py --ref am/rattle-lab-ep03-mcp                       # as committed
python3 -I tools/run_ep03_attacks.py --patch proposals/ep03/ep03-p1-exact-names.diff \
  --sandbox-parent /mnt/c/SOME/FOLDER                                                  # P1, on a case-insensitive disk
```

The runner takes EP03 from git, copies the sandbox fixture under `--sandbox-parent` (deleted afterwards), and applies patches to the scratch copy only.
