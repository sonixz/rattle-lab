// The preflight is run for real: these tests check its contract, not this host's verdict.
// SPDX-License-Identifier: Apache-2.0
import { test } from "node:test";
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { mkdtempSync, readFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import path from "node:path";
import { ROOT } from "../../scripts/lib/paths.mjs";

const script = path.join(ROOT, "scripts", "preflight.sh");
/** @param {string[]} args */
const run = (args) => execFileSync("bash", [script, ...args], { encoding: "utf8" });

const EXPECTED_IDS = [
  "platform",
  "cpu_x86_64_v3",
  "cpu_cores",
  "memory",
  "disk_free",
  "bash",
  "coreutils",
  "git",
  "rustup",
  "bazel",
];

test("--json emits valid JSON with every check", () => {
  const report = JSON.parse(run(["--json"]));
  assert.equal(report.schema, "rattle-lab.preflight/1");
  assert.match(report.upstream.revision, /^[0-9a-f]{40}$/);
  assert.deepEqual(
    report.checks.map((/** @type {{id: string}} */ c) => c.id),
    EXPECTED_IDS,
  );
  for (const c of report.checks) {
    assert.ok(["pass", "warn", "fail"].includes(c.status), `bad status for ${c.id}`);
    assert.equal(typeof c.observed, "string");
  }
});

test("verdict agrees with the failure count", () => {
  const report = JSON.parse(run(["--json"]));
  const fails = report.checks.filter((/** @type {{status: string}} */ c) => c.status === "fail");
  assert.equal(report.failures, fails.length);
  assert.equal(report.verdict, fails.length === 0 ? "ready" : "not_ready");
});

test("the upstream pin matches evidence/upstream-pin.md", () => {
  const report = JSON.parse(run(["--json"]));
  const pin = readFileSync(path.join(ROOT, "evidence", "upstream-pin.md"), "utf8");
  assert.ok(pin.includes(report.upstream.revision));
});

test("text output ends with a verdict line", () => {
  assert.match(run([]), /Verdict: (ready|not_ready)\./);
});

test("--out writes the same report to a file", () => {
  const dir = mkdtempSync(path.join(tmpdir(), "preflight-"));
  try {
    const file = path.join(dir, "out.json");
    run(["--json", "--out", file]);
    assert.equal(JSON.parse(readFileSync(file, "utf8")).schema, "rattle-lab.preflight/1");
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test("the output never contains the user's home directory", () => {
  const home = process.env.HOME;
  if (home && home !== "/") assert.ok(!run(["--json"]).includes(home));
});

test("unknown options exit with status 2", () => {
  assert.throws(
    () => run(["--bogus"]),
    (/** @type {any} */ e) => e.status === 2,
  );
});
