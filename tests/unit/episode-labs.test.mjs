// SPDX-License-Identifier: Apache-2.0
// The episode lab contract: a conforming lab passes, each broken rule is named, and the runner
// runs a lab's tests and reports a failing one.
import { test } from "node:test";
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { mkdirSync, mkdtempSync, rmSync, writeFileSync } from "node:fs";
import os from "node:os";
import path from "node:path";
import { ROOT } from "../../scripts/lib/paths.mjs";
import { checkLab, findLabs, SCHEMA } from "../../scripts/lib/episode-labs.mjs";

const README = "# Lab\n\n## Run\n\n`python3 -m unittest`\n\n## Limits\n\nA test fixture.\n";

/**
 * @param {Record<string, unknown>} [overrides]
 * @param {string} [name]
 * @param {string} [readme]
 */
function makeRepo(overrides = {}, name = "ep03-mcp", readme = README) {
  const root = mkdtempSync(path.join(os.tmpdir(), "episode-labs-"));
  const dir = path.join(root, "labs", name);
  mkdirSync(dir, { recursive: true });
  mkdirSync(path.join(root, "shared"), { recursive: true });
  writeFileSync(path.join(dir, "README.md"), readme);
  const manifest = {
    schema: SCHEMA,
    episode: 3,
    title: "A lab",
    area: "design",
    status: "draft",
    test: ["node", "-e", "process.exit(0)"],
    requires: ["node"],
    network: false,
    timeoutSeconds: 30,
    uses: ["shared"],
    ...overrides,
  };
  writeFileSync(path.join(dir, "lab.json"), JSON.stringify(manifest));
  return root;
}

test("a conforming lab has no problem", () => {
  const root = makeRepo();
  try {
    assert.deepEqual(findLabs(root), ["ep03-mcp"]);
    assert.deepEqual(checkLab(root, "ep03-mcp").problems, []);
  } finally {
    rmSync(root, { recursive: true, force: true });
  }
});

const broken = [
  [{ episode: 4 }, /does not match the folder's ep03/],
  [{ network: true }, /network must be false/],
  [{ test: "python3 -m unittest" }, /argv, no shell/],
  [{ test: ["pip", "install", "mcp"], requires: ["pip"] }, /fetching command/],
  [{ test: ["python3", "/srv/lab/x.py"], requires: ["python3"] }, /absolute or home/],
  [{ requires: [] }, /requires must list the test command/],
  [{ uses: ["../outside"] }, /without \.\./],
  [{ uses: ["no-such-dir"] }, /does not exist/],
  [{ status: "measured" }, /needs an evidence path/],
  [{ area: "someone" }, /area must be one of/],
  [{ timeoutSeconds: 3600 }, /timeoutSeconds/],
];
for (const [override, pattern] of broken) {
  test(`a lab with ${JSON.stringify(override)} is refused`, () => {
    const root = makeRepo(/** @type {Record<string, unknown>} */ (override));
    try {
      const { problems } = checkLab(root, "ep03-mcp");
      assert.ok(
        problems.some((p) => /** @type {RegExp} */ (pattern).test(p)),
        problems.join("; "),
      );
    } finally {
      rmSync(root, { recursive: true, force: true });
    }
  });
}

test("a README without Run and Limits, and a badly named folder, are refused", () => {
  const root = makeRepo({}, "EP3_mcp", "# Lab\n");
  try {
    const { problems } = checkLab(root, "EP3_mcp");
    assert.ok(problems.some((p) => p.includes("epNN-<name>")));
    assert.ok(problems.some((p) => p.includes("## Run")));
    assert.ok(problems.some((p) => p.includes("## Limits")));
  } finally {
    rmSync(root, { recursive: true, force: true });
  }
});

test("the runner passes a passing lab and fails a failing one", () => {
  const script = path.join(ROOT, "scripts", "check-episode-labs.mjs");
  const ok = makeRepo();
  const bad = makeRepo({ test: ["node", "-e", "console.log('boom'); process.exit(3)"] });
  try {
    const pass = spawnSync(process.execPath, [script, "--run", "--root", ok], { encoding: "utf8" });
    assert.equal(pass.status, 0, pass.stdout);
    assert.match(pass.stdout, /pass ep03-mcp/);
    const fail = spawnSync(process.execPath, [script, "--run", "--root", bad], {
      encoding: "utf8",
    });
    assert.equal(fail.status, 1);
    assert.match(fail.stdout, /FAIL ep03-mcp: .*exit 3/);
    assert.match(fail.stdout, /\| boom/);
  } finally {
    rmSync(ok, { recursive: true, force: true });
    rmSync(bad, { recursive: true, force: true });
  }
});

test("the curriculum labs (NN-name) are not episode labs", () => {
  assert.ok(findLabs(ROOT).every((name) => name.startsWith("ep")));
});
