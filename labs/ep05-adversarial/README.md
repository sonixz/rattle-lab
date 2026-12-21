# EP05 · Adversarial tests: where the guarantee stops

> 2026-12-21 · episode lab, area media (temporary technical assignment) · status **draft** · Attacks the [EP04 adapter](../ep04-integration/README.md) and EP02's rule through it. No Rattle program was compiled, run or proved; nothing here says otherwise.

Episode 5 asks where a guarantee stops. This lab answers for the code that exists: an attacker who controls the request, an engine that misbehaves or lies, and a caller whose storage does not compare paths the way the rule does. Each attack has an expected outcome; the suite is checked against weakened copies of the adapter, so it is known to catch what it claims to.

| Check                                                                                               | Status                                                                                                           |
| --------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| 48 hostile engine behaviours, each denied with its reason, within the timeout                       | **measured**, [evidence](../../evidence/ep05/2026-12-21-run.md)                                                  |
| No inherited environment, working directory `/`, no process left after timeout                      | **measured**, same evidence                                                                                      |
| 42 hostile requests through adapter and reference engine                                            | **measured**, same evidence                                                                                      |
| 4,000 seeded mutations of an engine answer: none forges an allow                                    | **measured**, same evidence                                                                                      |
| 12 weakened adapters (mutants): 11 make the suite fail; A12 is equivalent and survives, as recorded | **measured**, same evidence, [record](../../evidence/ep05/2026-12-21-adapter-mutations.json)                     |
| 26 attacks on EP03's MCP server                                                                     | `not_run`: prepared in [`vectors/ep03-mcp-calls.json`](vectors/ep03-mcp-calls.json); the server is not on `main` |
| Any attack on a Rattle engine                                                                       | `not_run`: none exists                                                                                           |

## Threat model

| Attacker controls                                                | Examples                                                                                                                                                     | Where                                                    |
| ---------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------- |
| the request (an MCP client, an agent)                            | `..`, empty segments, backslashes, NUL and newlines, `*` as principal or action, lookalike letters, huge paths, wrong types                                  | [`vectors/requests.json`](vectors/requests.json)         |
| the engine (bug, compromise, wrong build)                        | silence, sleep, crash after allow, floods, two answers, duplicate keys, `NaN`, wrong id, a reference engine claiming to be Rattle, an extra `"proved": true` | [`engines/hostile.py`](engines/hostile.py)               |
| the bytes between them                                           | random insertions, deletions and copies in a valid allow                                                                                                     | [`tests/test_output_fuzz.py`](tests/test_output_fuzz.py) |
| the caller's storage (not an attacker's choice, but exploitable) | case-insensitive disks, percent-decoding after the decision                                                                                                  | [`tests/test_findings.py`](tests/test_findings.py)       |

Out of scope: the policy file's author (trusted), the host's kernel, and timing side channels.

## Findings

Established by a test that passes today. None is a bug in the adapter; each is a duty of the caller, now written in the [contract](../ep04-integration/CONTRACT.md#guarantees-the-caller-still-owes).

| Id  | Finding                                                                                                                                                                                                                                                                                                         | Evidence                        |
| --- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------- |
| F1  | EP02's rule compares paths byte for byte. On a case-insensitive disk, `bob` reading `/projects/ALPHA/plan.md` is allowed by rule 5, but names the file that rule 6 denies (`/projects/alpha/plan.md`). The same holds for `ops` deleting `/BACKUPS/db.dump` (rule 8), and for Windows' trailing dot (`alpha.`). | `test_f1_…`, vectors r38 to r40 |
| F2  | The rule decides on the literal string. `/public/%2e%2e/projects/alpha/secrets/key` is allowed by rule 1; a caller that percent-decodes after deciding reads a path the rule refuses.                                                                                                                           | `test_f2_…`, vectors r41, r42   |
| F3  | EP02's engine on its own accepts control characters inside a segment (`/public/a\nb` is allowed by rule 1). The adapter refuses them before any engine runs, so through EP04 it is denied.                                                                                                                      | `test_f3_…`, vector r08         |

Question for EP03 (Q1): listing `/projects` as `bob` is allowed and shows the name `alpha`, a folder he may not read. Is a name a leak? Prepared as call m15.

## Run

Needs Python 3.10 or later on a POSIX system; nothing is installed or downloaded.

```sh
cd labs/ep05-adversarial
python3 -I -m unittest discover -s tests -v      # 11 tests, about 20 s (several attacks wait for the 1 s timeout)
python3 -I tools/mutate_adapter.py --out OUT.json   # 12 mutants, each runs the whole suite: a few minutes
```

From the repository root: `node scripts/check-episode-labs.mjs --run --only ep05-adversarial`. The mutation run is not part of the lab's `test` command, because it takes minutes; its record is in `evidence/ep05/`.

### For EP03

[`vectors/ep03-mcp-calls.json`](vectors/ep03-mcp-calls.json) holds 26 tool calls for EP03's server (`list_dir`, `read_file`, `write_file`, `delete_file`, test tokens `ep03-test-token-<principal>`): identity, traversal, symbolic links, a check-then-use race, listing, limits, types, a hostile or missing engine behind EP04, and logs. They are written against the tool names in fd0d2d32's working tree on 2026-12-21 and have **not been run**. EP03 owns its tests; these are offered, not imposed.

## Limits

- The suite attacks **this** adapter and EP02's rule. Passing it says the adapter fails closed against these attacks, not against every attack, and nothing about an engine's correctness beyond the vectors.
- The fuzz test mutates one valid answer with a fixed seed; it is not coverage-guided.
- The findings were shown on the rule, not on a real case-insensitive disk: the tests run on Linux, where `/projects/ALPHA` is a different folder.
- Timing bounds (answer within the timeout plus 2 s) are generous so as not to flake on a loaded runner; they are not a performance claim.
- POSIX only. The process-survival test reads `/proc`, so it runs on Linux only.
