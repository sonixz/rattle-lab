# Rattle toolchain audit on the maintainer host (2026-12-21)

**Result: measured.** The host can run AnTT, Rattle's proof checker, but has no Rattle compiler and cannot build one. No Rattle program was compiled or proved. Nothing on the system was changed for this audit: no package, no WSL setting, no new toolchain.

## Commands and output

Run by the integrator, loop 008. Paths outside the repository are written `<scratch>`.

| Check                                | Command                                     | Output                                                                                                                                                       |
| ------------------------------------ | ------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| rustup                               | `rustup --version`; `rustup toolchain list` | rustup 1.29.4; one toolchain, `nightly-2026-08-15-x86_64-unknown-linux-gnu` (installed for the user in Loop 003, from upstream's `antt/rust-toolchain.toml`) |
| stable Rust                          | `rustup run stable rustc --version`         | "toolchain 'stable-x86_64-unknown-linux-gnu' is not installed"                                                                                               |
| musl target, needed by the bootstrap | `rustup target list --installed`            | `x86_64-unknown-linux-gnu` only                                                                                                                              |
| Bazel                                | `command -v bazel bazelisk`                 | not found                                                                                                                                                    |
| Rattle                               | `command -v rattle`                         | not found                                                                                                                                                    |
| Prebuilt Rattle                      | `gh release list -R anthropics/rattle`      | no release                                                                                                                                                   |
| AnTT                                 | `ls -l <scratch>/antt-run/target/release/`  | `antt` 56,484,928 bytes, `antt-core` 6,511,096 bytes, built 2026-12-19 at the pin; `antt --version` gives build `src-84206f36…`                              |
| Upstream clone                       | `git rev-parse HEAD`; `git status --short`  | `3237c1496bb7566637d2bacf51c67d8c984d4e56`, clean                                                                                                            |
| Memory                               | `/proc/meminfo`, `nproc`                    | MemTotal 16,266,444 kB (15.5 GiB), swap 4 GiB, 12 CPUs                                                                                                       |

## What building Rattle would take (upstream, at the pin)

- `rattle/README.md`, "Building from source": "Bootstrapping the compiler takes four to six hours on 12 cores with 32 GiB of memory. You will need rustup, network access, Bash 4.4 or later, the GNU command line tools (coreutils 8.31 or later), and the x86 model in `../x86-model`", then `rustup target add x86_64-unknown-linux-musl` and `./bootstrap.sh`.
- `rattle/README.md`: "The Rattle compiler is written in Rattle, so something else has to compile it first. We use AnTT for this".
- The bootstrap scripts call AnTT with `--memory-limit 256GiB` (`rattle/bootstrap/assemble.sh:99`, `modules.sh:25`); `steps.sh:132`: "Each job takes up to 4 GiB".
- `rattle/reference/README.md`: a second front end written in AnTT exists, but it "has to accept the compiler, for the bootstrap"; using it on one program is not a documented path, and it rests on thousands of lines of the compiler's specifications.

## Verdict

| Path to a Rattle proof of the engine                                           | Feasible here? | Why                                                                                                                            |
| ------------------------------------------------------------------------------ | -------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| Bootstrap the compiler, write the engine in Rattle, build it (which proves it) | **no**         | 15.5 GiB against 32 GiB; 4–6 h; needs the musl target and network; raising WSL's memory is a system change the owner ruled out |
| Use a prebuilt `rattle`                                                        | **no**         | none is published                                                                                                              |
| Prove a model of the rule in AnTT                                              | **yes, done**  | [experiment results](2026-12-21-experiment.md#results-by-editorials-slot), E08 and E09                                         |
| A cloud host with 32 GiB                                                       | not tried      | costs money; out of scope without the owner's approval ([build options](../../docs/build-options.md))                          |

## Limits

- The AnTT executables live in a scratch folder outside the repository; a cleanup of that folder would remove them, and rebuilding takes about 22 minutes ([Loop 003](../antt/README.md)).
- This audit read the upstream scripts; it did not run any part of the bootstrap.
