# EP02 source quotes (2026-12-21)

Quotes that the [EP02 roadmap](../../docs/ep02-roadmap.md) relies on, with the command that fetched each source. Retrieved 2026-12-21 by the integrator (loop 007). Nothing was compiled or run: these are what the sources say, not what the lab measured.

## Upstream Rattle, at the pin `3237c1496bb7566637d2bacf51c67d8c984d4e56`

Fetched with `curl -sfL https://raw.githubusercontent.com/anthropics/rattle/<pin>/<file>`.

| Id  | File and line             | Quote                                                                                                                                                                                                                                        |
| --- | ------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| U1  | `README.md:8`             | "Rattle is a Rust-like, dependently-typed language with the following goals:"                                                                                                                                                                |
| U2  | `README.md:96`            | "Rattle's syntax, type system, MIR, and standard library all follow Rust's, and our borrow checker follows Polonius."                                                                                                                        |
| U3  | `README.md:11`            | "Rattle aims for 10x faster debug builds than Rust and fast incremental builds, with less than 100ms from an edit to a binary in incremental mode." (a goal, not a result)                                                                   |
| U4  | `rattle/docs/GUIDE.md:30` | "Building a crate also verifies it, […] and the build fails unless every proof checks, apart from any modules that its Bazel file lists as unproved."                                                                                        |
| U5  | `rattle/docs/GUIDE.md:33` | "`proved = False` in a rule skips its proofs […] Rattle makes no guarantees for these builds, even for safe code."                                                                                                                           |
| U6  | `rattle/docs/GUIDE.md:37` | "The easiest way to get started is the Rust dialect, which you get from `#![dialect(Rust)]` or a `.rs` file. In this dialect, overflows and out of bounds indices panic, floats can be NaN, and every type that you declare can be dropped." |
| U7  | `rattle/docs/GUIDE.md:48` | "This only shows that the program is safe, so it may still panic, run forever or print the wrong answer. The two dialects can call each other"                                                                                               |
| U8  | `README.md:58`            | "Full user-space applications, such as GCC, Python, Java with its JIT, nginx and Doom run." (on the formal x86 processor model, not in Rattle)                                                                                               |
| U9  | `README.md:89`            | "How can we make it easy to incrementally adopt Rattle within an existing Rust crate graph as well as from other language ecosystems, like JavaScript, the JVM, and .NET?" (listed as an open question)                                      |

`grep -niE 'python'` over `README.md`, `rattle/README.md` and `rattle/docs/GUIDE.md` at the pin finds only U8. Upstream states **no Python interoperability** in these files.

## Python documentation (current version, not pinned)

Fetched with `curl -sfL https://docs.python.org/3/library/<page>.html`; the local interpreter is Python 3.12.3 (not used to run anything).

| Id  | Page                    | Quote                                                                         |
| --- | ----------------------- | ----------------------------------------------------------------------------- |
| P1  | `library/typing.html`   | "The Python runtime does not enforce function and variable type annotations." |
| P2  | `library/stdtypes.html` | "Integers have unlimited precision."                                          |

## The Rust Reference (current version, not pinned)

Fetched with `curl -sfL https://doc.rust-lang.org/reference/<page>.html`.

| Id  | Page                                  | Quote                                                                                                                                                                                   |
| --- | ------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| R1  | `expressions/operator-expr.html`      | "Integer operators will panic when they overflow when compiled in debug mode. The -C debug-assertions and -C overflow-checks compiler flags can be used to control this more directly." |
| R2  | `behavior-not-considered-unsafe.html` | "Other kinds of builds may result in panics or silently wrapped values on overflow, at the implementation's discretion."                                                                |

## Limits

- The Python and Rust pages are the current online versions, not pinned. Before a script line quotes them, editorial records the version shown on the page.
- No Python, Rust or Rattle program was run for this file. The roadmap's runs (gate G2) are `planned`.
