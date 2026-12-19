# BACKLOG · Rattle Lab

> What is left, in order. Proposals until the owner decides. Last updated: 2026-12-19 · after Loop 001

## Next (Loop 002, proposed)

1. Owner reviews Loop 001; fixes from that review.
2. Activate GitHub Pages per [the runbook](docs/pages-runbook.md), with approval; verify the live site on desktop and phone; record the run.
3. Confirm the first CI run on GitHub is green, including the gitleaks scan.
4. Make `404.html` robust on deep paths under Pages (it uses relative links, which break on nested missing URLs).
5. Ask one or two independent readers to run the preflight and read labs 00 and 03; record what confused them.

## Then (Loop 003, blocked)

1. Find a host that passes the preflight (32 GiB RAM, x86-64 Linux); owner approves the time and any cost.
2. Bootstrap the toolchain at the pinned revision outside the repository; record commands, durations and output.
3. Compile lab 01's program; record the verdict exactly.

## Later

1. Turn labs 02–05 into crates the checker accepts; move each to measured with evidence.
2. Lab 06 and 07 crates (original designs).
3. Lab 08: publish a comparison method before any number; then measure.
4. Lab 09: pre-register, run, publish raw transcripts and the checker's verdicts.
5. Read and summarise the AnTT primer and the Verus guide for the related-work section.
6. Consider generating the Learn page from lab READMEs if content drifts.
7. Re-check upstream for a new revision; re-pin only with the owner's decision.

## Known small issues

- Dev-only `npm audit` findings (4 low) via linters; revisit when upstream packages update.
- Shared header and footer are duplicated across pages (see ADR 0001).
