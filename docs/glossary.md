# Glossary

Short definitions of the terms used across the labs. The same list, searchable, is on the website's [concepts page](../public/concepts.html#glossary). Upstream facts come from the [pinned revision](../evidence/upstream-pin.md).

## Terms

### AnTT

The proof assistant used for Rattle's contracts and proofs. It implements Cartesian cubical type theory and is inspired by Agda and cooltt. A research preview, like Rattle.

### axiom

A fact assumed without proof. Off by default; a crate opts in (for example to excluded middle) in its Bazel file, and every dependent crate must list it too. Verification prints each axiom used.

### Bazel

The build system Rattle crates use. A `rattle_library` or `rattle_binary` rule builds and verifies a crate. Upstream pins version 9.3.1.

### bootstrap

Building the compiler from source with no prebuilt Rattle binary: Cargo builds AnTT, AnTT runs a first compiler, which builds the real one, which rebuilds itself until two builds match byte for byte.

### Copy

A type whose values may go out of scope and be duplicated freely. No destructor.

### Drop

A type whose values may go out of scope (affine), optionally running a destructor. Deriving it gives Rust's usual behaviour.

### ensures

The part of a contract a function guarantees when it returns. Refers to the return value as `result`.

### ghost

Exists only in proofs and contracts, never at run time. Ghost fields hold invariants.

### goal

One fact the compiler needs you to prove. The build prints each open goal with what is known at that point.

### hole

A `?` in a proof: the build prints what is needed there. A finished, verified build cannot contain holes.

### linear

The default kind of type in Rattle: each value must be consumed exactly once.

### measured

Lab status: it ran here, and the command and output are recorded in `evidence/`.

### MIR

The compiler's mid-level intermediate representation. Rattle gives it formal semantics; proofs are about MIR, not about source text.

### model

The mathematical value that stands for a program value in contracts, for example a natural number for a counter struct.

### not_run

Lab status: a check that could not run. The reason is always stated, and it is carried to the next loop.

### requires

The part of a contract every verified caller must prove before calling. Nothing checks it at run time.

### Rust dialect

Enabled by `#![dialect(Rust)]` or a `.rs` file. Overflows and bad indices panic, as in Rust, so you can start without proofs.

### tactic

A procedure that searches for part of a proof, such as `grind_qf` (equalities and arithmetic) or `omega` (linear arithmetic).

### total

`#[total]`: the function does not panic and terminates if no thread is starved. Total code does no IO.

### trusted base

What a guarantee relies on without proof: checker kernel, front end, machine model, build tools and more.

### unconfined

`#[unconfined]`: the function may exit and do any IO, such as printing.

### verdict

What a verified build establishes about a program. Without contracts, it says only that the program is safe (no undefined behaviour), not that it is correct.

## Lab statuses

| Status     | Meaning                                                                                      |
| ---------- | -------------------------------------------------------------------------------------------- |
| `measured` | Ran in this lab; command and output recorded in `evidence/`.                                 |
| `outlined` | The lesson is written; nothing in it has been executed here yet.                             |
| `planned`  | On the roadmap; not written in depth.                                                        |
| `not_run`  | A check that could not run; the reason is always given and carried to the next loop.         |
| `blocked`  | Cannot go further without a change: resources, approval or an upstream fix.                  |
| `verified` | Reserved for a proof whose checker ran and accepted it, with the run recorded. Not used yet. |
