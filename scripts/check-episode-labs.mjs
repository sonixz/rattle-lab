// Check every labs/epNN-*/ folder against the episode lab contract and, with --run, run each
// lab's tests one after the other (never in parallel, to keep the machine's load low).
// Usage: node scripts/check-episode-labs.mjs [--run] [--root DIR] [--only epNN-name]
// Exit 0 when every lab conforms (and passes, with --run); 1 otherwise.
// SPDX-License-Identifier: Apache-2.0
import { spawnSync } from "node:child_process";
import path from "node:path";
import { performance } from "node:perf_hooks";
import { ROOT } from "./lib/paths.mjs";
import { checkLab, findLabs } from "./lib/episode-labs.mjs";

const args = process.argv.slice(2);
const run = args.includes("--run");
const root = path.resolve(valueOf("--root") ?? ROOT);
const only = valueOf("--only");

/** @param {string} flag */
function valueOf(flag) {
  const i = args.indexOf(flag);
  return i >= 0 ? args[i + 1] : undefined;
}

/** @param {string} command */
function onPath(command) {
  return spawnSync("sh", ["-c", 'command -v "$1" >/dev/null', "sh", command]).status === 0;
}

const labs = findLabs(root).filter((name) => !only || name === only);
let failed = 0;
if (labs.length === 0) console.log("No episode lab (labs/epNN-*) on this branch.");

for (const name of labs) {
  const { problems, manifest } = checkLab(root, name);
  if (problems.length || !manifest) {
    failed++;
    console.log(`FAIL ${name}: does not meet the contract`);
    for (const p of problems) console.log(`  - ${p}`);
    continue;
  }
  if (!run) {
    console.log(`ok   ${name}: episode ${manifest.episode}, ${manifest.area}, ${manifest.status}`);
    continue;
  }
  const missing = manifest.requires.filter((c) => !onPath(c));
  if (missing.length) {
    failed++;
    console.log(`FAIL ${name}: missing on PATH: ${missing.join(", ")}`);
    continue;
  }
  const start = performance.now();
  const result = spawnSync(manifest.test[0], manifest.test.slice(1), {
    cwd: path.join(root, "labs", name),
    encoding: "utf8",
    timeout: manifest.timeoutSeconds * 1000,
    env: { ...process.env, PYTHONDONTWRITEBYTECODE: "1" },
  });
  const seconds = ((performance.now() - start) / 1000).toFixed(1);
  const output = `${result.stdout ?? ""}${result.stderr ?? ""}`.trim();
  if (result.status === 0) {
    console.log(`pass ${name}: ${manifest.test.join(" ")} (${seconds} s)`);
  } else {
    failed++;
    const why = result.error ? String(result.error) : `exit ${result.status ?? result.signal}`;
    console.log(`FAIL ${name}: ${manifest.test.join(" ")} (${why}, ${seconds} s)`);
    console.log(
      output
        .split("\n")
        .slice(-30)
        .map((l) => `  | ${l}`)
        .join("\n"),
    );
  }
}

console.log(`${labs.length} episode lab(s), ${failed} failing.`);
process.exit(failed ? 1 : 0);
