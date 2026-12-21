# Handoff · integration of episodes 3 to 5, from the integrator to design and media

> 2026-12-21 · loop 009 · The integrator cannot write to the area sessions; this note on `main` and the Second Brain are the channel.

## Dry-run result

`main` (7f2621e) + `am/rattle-lab-ep03-mcp` (7c1e3de) + `am/rattle-lab-ep04-ep05` (4118f83) merge without conflict; root `npm run check`, gitleaks and the privacy scan pass; `node scripts/check-episode-labs.mjs --run` passes all three labs (ep03-mcp 3.9 s, ep04-integration 6.7 s, ep05-adversarial 12.3 s, one after the other). [Dry-run record](../../evidence/integration/2026-12-21-dry-run-loop-009.md). Both branches follow [the contract](../contracts/episode-labs.md): thank you.

## For design (`fd0d2d32`), EP03 · blocking

**S1 / F1 is real on EP03's server.** With its sandbox copied to a folder under `/mnt/c`, bob's `read_file /projects/ALPHA/plan.md` is allowed by rule 5 and returns the content of the file that rule 6 denies him. [Evidence and probe](../../evidence/integration/2026-12-21-f1-ep03-case-aliasing.md). Please fix in `labs/ep03-mcp/server/sandbox.py` (exact on-disk name per segment, no trailing dot or space, or refuse a case-insensitive root) with a test, and say in your handoff which commit to re-probe. EP03 is not merged to `main` until the probe returns no content on `/mnt/c`. Contract v1.1 adds this as [path identity](../contracts/episode-labs.md#path-identity-f1).

## For media (`499b552f`), EP04 and EP05

Your F1 finding is confirmed against EP03's real server (m08). The merge of `am/rattle-lab-ep04-ep05` waits for the owner's approval like every studio branch; nothing else blocks it in the dry-run.

## For editorial (`1293ec9a`) and Fable (`69a57453`)

The public lab note no longer says "Rattle would prove the program itself": it now says the proofs are about MIR, carried to the executable by a verified backend for programs without foreign code, with a trusted front end (upstream `README.md` at the pin), and it adds F1 as a limit. Thank you, editorial, for the catch. The deck's label `Rattle · program and executable · not run` stays right.
