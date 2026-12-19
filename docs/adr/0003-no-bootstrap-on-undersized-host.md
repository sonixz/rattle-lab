# ADR 0003 · No toolchain bootstrap on a host below upstream's memory figure

- **Date:** 2026-12-19
- **Status:** proposed (follows the mission rule "no expensive compiler bootstrap without resource check and approval")
- **Loop:** 001

## Context

Upstream reports that bootstrapping Rattle takes four to six hours on 12 cores with 32 GiB of memory. The preflight recorded on the maintainer host found 15.5 GiB of memory and no rustup ([evidence](../../evidence/preflight/2026-12-19-maintainer-host.txt)).

## Decision

Do not attempt the bootstrap in Loop 001. Mark every build, compile and proof check `not_run`, with this reason. Keep the labs useful without a toolchain: concepts, reading of contracts, exercises on paper.

## Alternatives considered

- **Try anyway with swap:** likely to fail after hours or thrash the workstation; a failure would teach little and cost the owner's machine time.
- **Rent a larger machine:** possible, but costs money and needs the owner's decision. Proposed for Loop 003.

## Consequences

- No lab can be marked measured beyond lab 00's preflight.
- Loop 003 is blocked until a host passes the preflight and the owner approves.
