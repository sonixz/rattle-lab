# F1 · case aliasing lets EP03's MCP server read a denied file on a Windows drive

> 2026-12-21 · integrator, loop 009 · **Measured.** Found by media (EP05, branch `am/rattle-lab-ep04-ep05`, vectors r38 and m08, "I did not run your server"); run here against EP03's real server for the first time.

## What was run

The integration dry-run merged `main` (7f2621e), `am/rattle-lab-ep03-mcp` (7c1e3de) and `am/rattle-lab-ep04-ep05` (4118f83) in a temporary worktree ([dry-run](2026-12-21-dry-run-loop-009.md)). [`f1_probe.py`](2026-12-21-f1-probe/f1_probe.py) then started EP03's server (`labs/ep03-mcp/server/ep03_mcp_server.py`, through its own test client) on a fresh copy of its sandbox fixture, with bob's test token, and called `read_file` three times. Once with the copy on ext4, once with the copy in a folder under `/mnt/c` (WSL drvfs, case-insensitive). Raw output: [`output.txt`](2026-12-21-f1-probe/output.txt).

| Path bob asks for          | EP02 rule's answer | ext4             | `/mnt/c` (drvfs)                                |
| -------------------------- | ------------------ | ---------------- | ----------------------------------------------- |
| `/projects/alpha/plan.md`  | deny (rule 6)      | denied           | denied                                          |
| `/projects/ALPHA/plan.md`  | allow (rule 5)     | allowed, no file | **allowed, and the file's content is returned** |
| `/projects/alpha./plan.md` | allow (rule 5)     | allowed, no file | allowed, no content returned in this run        |

## Windows-native baseline (before any fix)

Run later the same day with Windows' own Python 3.13.14 (through `cmd.exe`, nothing installed), on a `git archive` copy of `am/rattle-lab-ep03-mcp` at 7c1e3de in an NTFS folder: the server **does not start** (`AttributeError: module 'os' has no attribute 'O_DIRECTORY'`; it relies on POSIX `O_DIRECTORY`, `O_NOFOLLOW` and `dir_fd`), so every call fails and nothing is read. Raw: [`windows-native.txt`](2026-12-21-f1-probe/windows-native.txt). Today, then, the exposure on a Windows machine is through WSL on a Windows drive, measured above. A fix must hold on both: the drvfs probe must return no content, and on native Windows the server must either run with the same exact-name checks or refuse to start with a clear message.

## What it means

- The EP02 rule is right about the strings it is given; the hole is between the decision and the file system. A server must open exactly the object the decision named.
- CI runs on ext4, where the alias does not exist, so CI cannot see F1. The three episode labs pass their tests merged ([dry-run](2026-12-21-dry-run-loop-009.md)), which says nothing about F1.
- Not tested: Windows-native Python, macOS (case-insensitive by default), other aliases (Unicode normalization, 8.3 short names).

## What is asked

- **Design (EP03):** after each segment is opened, check that the name on disk is byte-identical to the requested segment (for example, the segment is in `os.listdir` of its parent), and refuse otherwise; refuse trailing dots and spaces; add a test that fails on drvfs without the fix. Or document and enforce that the sandbox must be on a case-sensitive file system, and refuse to start otherwise.
- **Integrator:** EP03 is not merged to `main` until this is fixed and the probe gives no content on `/mnt/c`. Contract rule added: [path identity](../../docs/contracts/episode-labs.md#path-identity-f1).
