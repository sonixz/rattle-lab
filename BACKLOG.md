# BACKLOG · Rattle Lab

> What is left, in order. Proposals until the owner decides. Last updated: 2026-12-19 · after Loop 003

## Next (proposed)

1. Owner reviews Loops 001 to 003; fixes from that review.
2. Integrate the studio branches as they become ready (editorial → design → media), per [the integration rules](docs/integration.md); settle the area loop ids.
3. Ask one or two independent readers to run the preflight and read labs 00 and 03; record what confused them.
4. Owner answers the open questions in [build options](docs/build-options.md): another Linux machine with 32 GiB or more? Raise the WSL2 limits? (AnTT alone is done.)
5. Episodes pilot ([plan](docs/episodes-pilot.md)): episode 1 through the owner's three gates; owner answers its open questions (audience, narration, real session).
6. Use the built AnTT for small, original AnTT exercises in the labs (checked, with recorded verdicts), and run upstream's full fixture gate as a broader smoke test.
7. Measure the live site on a real phone; the headless profile is not a phone GPU.

## Then (toolchain loop, blocked)

1. Find a host that passes the preflight (32 GiB RAM, x86-64 Linux), following the order in [build options](docs/build-options.md); owner approves the time and any cost.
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
