# Contract `rattle-lab.decision/1`

> 2026-12-21 · EP04 · **Proposed, stable from this commit**: a change that breaks it gets a new name (`/2`), never an edit. Implemented by [`adapter/decision_engine.py`](adapter/decision_engine.py) and checked by [`tests/`](tests/). Schemas: [request](contract/request.schema.json), [response](contract/response.schema.json).

How a program asks an external decision engine whether one principal may perform one action on one path. The semantics are EP02's, unchanged: the same [policy format, rule and reasons](../../experiments/ep02-file-authz/README.md#the-rule). The contract adds only a process boundary, an identity, and what happens when the engine misbehaves.

## Parties

| Party       | Is                                                                                                                       | Example                                          |
| ----------- | ------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------ |
| **Caller**  | the program that must enforce a decision; it calls the adapter's `decide(principal, action, path)` and obeys `.allowed`. | EP03's MCP server, before each file operation    |
| **Adapter** | checks the request, runs the engine, checks the answer, and turns anything wrong into deny                               | `DecisionEngine` in `adapter/decision_engine.py` |
| **Engine**  | a separate program that knows the policy and decides                                                                     | `backends/reference_ep02.py` (not Rattle)        |

## The exchange, one process per request

1. The adapter starts `ENGINE… --policy /absolute/POLICY.tsv`, in its own process group, with the working directory `/` and an environment holding only `PATH`, `LC_ALL` and `PYTHONIOENCODING` (no secrets are inherited).
2. It writes one line on the engine's standard input and closes it:

   ```json
   {
     "contract": "rattle-lab.decision/1",
     "id": "9f0c2a6e1b7d4c35",
     "principal": "alice",
     "action": "read",
     "path": "/public/readme.txt"
   }
   ```

   `id` is 16 fresh random hex digits per request.

3. The engine writes exactly one line on standard output and exits with status 0:

   ```json
   {
     "contract": "rattle-lab.decision/1",
     "id": "9f0c2a6e1b7d4c35",
     "decision": "allow",
     "reason": "allow-rule:1",
     "engine": { "name": "ep02-python-reference", "rattle": false }
   }
   ```

4. The adapter returns a `Decision`: `decision`, `reason`, `request_id`, `engine`, `fault`, `detail`, `seconds`. The caller grants the operation only if `allowed` is true, which means `decision == "allow"` **and** no fault.

The policy file is EP02's TSV format. A policy the engine refuses makes it exit non-zero, so every request is denied (`engine-crashed`); a policy is never read in part.

## Reasons

| Reason                  | Given by | Decision | Meaning                                                                       |
| ----------------------- | -------- | -------- | ----------------------------------------------------------------------------- |
| `allow-rule:N`          | engine   | allow    | rule N (from 1, in file order) allows, and no matching rule denies            |
| `deny-rule:N`           | engine   | deny     | rule N is the first matching deny (deny overrides allow)                      |
| `no-matching-rule`      | engine   | deny     | deny by default                                                               |
| `invalid-action`        | engine   | deny     | not read, write or delete                                                     |
| `invalid-path`          | engine   | deny     | not a clean absolute path (EP02 step 2)                                       |
| `request-invalid`       | adapter  | deny     | refused before any engine runs: see below                                     |
| `engine-unavailable`    | adapter  | deny     | no engine configured, or its program cannot be started                        |
| `engine-timeout`        | adapter  | deny     | no complete answer and exit within the timeout (2 s by default); group killed |
| `engine-crashed`        | adapter  | deny     | non-zero exit or signal, even after a well-formed allow                       |
| `engine-invalid-output` | adapter  | deny     | anything in the output that breaks the rules below, or more than 4,096 bytes  |

## What the adapter refuses

**Requests** (`request-invalid`): a field that is not a `str`; a principal that is empty, padded with spaces, or `*`; a control character (U+0000 to U+001F, U+007F) in any field; text that is not valid Unicode (lone surrogates); a principal over 128 characters, an action over 32, a path over 4,096. An action or path that is merely wrong goes to the engine, so EP02's own reasons come back.

**Responses** (`engine-invalid-output`): not exactly one line ending with `\n`; not UTF-8; a byte order mark; not JSON; `NaN` or `Infinity`; a duplicate key; any key missing or extra; a `contract` or an `id` other than the request's; an `engine` identity other than the one the caller expects; a decision other than `allow` or `deny`; an allow that does not cite an allow rule; a deny without a known reason.

## Identity, and what it does not prove

The caller names the engine it expects (`Engine(name, rattle)`); an engine that says it is anything else is refused. This stops a reference engine from passing for a Rattle one by mistake. It is **not** authentication: any program can print any identity. Nothing in this contract proves that an engine is correct, or that it was built by Rattle, or that any proof was checked. Correctness is checked only by EP02's shared vectors (`tests/test_contract.py`); the Rattle slot is empty ([why](backends/rattle/README.md)).

## Guarantees the caller still owes

The adapter decides on the strings it is given. The caller must:

- pass the exact path it will operate on, after any decoding (percent-encoding, Unicode normalization) and before any resolution it does not control;
- not operate on a different object than the one decided on: symbolic links, `..` produced after the check, or a file swapped between check and use (TOCTOU) are outside the contract;
- use storage where path comparison is byte-exact: on a case-insensitive file system `/projects/ALPHA` is `/projects/alpha`, but the rule is case-sensitive (EP05 finding [F1](../ep05-adversarial/README.md#findings));
- derive the principal from an authenticated identity, never from the client's own claim.

## Not covered

Batching, a long-running engine, Windows (the adapter uses POSIX process groups), and speed: the times in `Decision.seconds` show a run happened, they are not a benchmark.
