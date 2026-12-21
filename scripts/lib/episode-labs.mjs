// The episode lab contract (docs/contracts/episode-labs.md): every labs/epNN-<name>/ folder
// carries a lab.json manifest and a README; one runner checks them and runs their tests,
// one after the other, so no branch needs to touch the CI workflow.
// SPDX-License-Identifier: Apache-2.0
import { existsSync, readdirSync, readFileSync } from "node:fs";
import path from "node:path";

export const SCHEMA = "rattle-lab.episode-lab/1";
export const LAB_DIR_PATTERN = /^ep(\d{2})-[a-z0-9-]+$/;
const AREAS = ["integrator", "editorial", "design", "media", "fable"];
const STATUSES = ["draft", "measured"];
/** Commands that fetch or install: never allowed as a lab's test, which must run offline. */
const NETWORK_COMMANDS = [
  "curl",
  "wget",
  "pip",
  "pip3",
  "npm",
  "npx",
  "pnpm",
  "yarn",
  "git",
  "ssh",
];

/**
 * @typedef {object} LabManifest
 * @property {string} schema
 * @property {number} episode
 * @property {string} title
 * @property {string} area
 * @property {string} status
 * @property {string[]} test argv, run with the lab folder as working directory
 * @property {string[]} requires commands that must be on PATH
 * @property {false} network
 * @property {number} timeoutSeconds
 * @property {string[]} [uses] repository paths the lab reads (shared vectors, engines)
 * @property {string} [evidence] repository path of the lab's recorded results
 */

/**
 * @param {string} root repository root
 * @returns {string[]} lab folder names, sorted
 */
export function findLabs(root) {
  const labs = path.join(root, "labs");
  if (!existsSync(labs)) return [];
  return readdirSync(labs, { withFileTypes: true })
    .filter((e) => e.isDirectory() && e.name.startsWith("ep"))
    .map((e) => e.name)
    .sort();
}

/**
 * Check one lab folder against the contract. Returns the problems found (empty when it conforms).
 * @param {string} root repository root
 * @param {string} name folder name under labs/
 * @returns {{ problems: string[], manifest?: LabManifest }}
 */
export function checkLab(root, name) {
  const problems = [];
  const dir = path.join(root, "labs", name);
  const match = LAB_DIR_PATTERN.exec(name);
  if (!match) problems.push(`folder name must match epNN-<name> (lowercase): ${name}`);

  const readme = path.join(dir, "README.md");
  if (!existsSync(readme)) problems.push("README.md is missing");
  else {
    const text = readFileSync(readme, "utf8");
    for (const heading of ["Run", "Limits"]) {
      if (!new RegExp(`^##\\s+${heading}\\b`, "m").test(text)) {
        problems.push(`README.md needs a "## ${heading}" section`);
      }
    }
  }

  const file = path.join(dir, "lab.json");
  if (!existsSync(file)) return { problems: [...problems, "lab.json is missing"] };
  /** @type {any} */
  let m;
  try {
    m = JSON.parse(readFileSync(file, "utf8"));
  } catch (error) {
    return { problems: [...problems, `lab.json does not parse: ${String(error)}`] };
  }

  if (m.schema !== SCHEMA) problems.push(`schema must be "${SCHEMA}"`);
  if (!Number.isInteger(m.episode) || m.episode < 1)
    problems.push("episode must be a positive integer");
  else if (match && Number(match[1]) !== m.episode) {
    problems.push(`episode ${m.episode} does not match the folder's ep${match[1]}`);
  }
  if (typeof m.title !== "string" || !m.title.trim()) problems.push("title is required");
  if (!AREAS.includes(m.area)) problems.push(`area must be one of ${AREAS.join(", ")}`);
  if (!STATUSES.includes(m.status)) problems.push(`status must be one of ${STATUSES.join(", ")}`);
  if (m.network !== false) problems.push("network must be false: tests run offline");
  if (!Number.isInteger(m.timeoutSeconds) || m.timeoutSeconds < 1 || m.timeoutSeconds > 600) {
    problems.push("timeoutSeconds must be an integer from 1 to 600");
  }

  const argvOk = Array.isArray(m.test) && m.test.length > 0 && m.test.every(isPlainString);
  if (!argvOk) problems.push("test must be a non-empty array of strings (argv, no shell)");
  else {
    if (NETWORK_COMMANDS.includes(path.basename(m.test[0]))) {
      problems.push(`test must not start with a fetching command: ${m.test[0]}`);
    }
    if (m.test.some((/** @type {string} */ a) => path.isAbsolute(a) || a.startsWith("~"))) {
      problems.push("test must not use absolute or home paths");
    }
  }
  if (!Array.isArray(m.requires) || !m.requires.every(isPlainString)) {
    problems.push("requires must be an array of command names");
  } else if (argvOk && !m.requires.includes(m.test[0])) {
    problems.push(`requires must list the test command ${m.test[0]}`);
  }

  for (const key of ["uses", "evidence"]) {
    const values = key === "uses" ? m.uses : m.evidence === undefined ? undefined : [m.evidence];
    if (values === undefined) continue;
    if (!Array.isArray(values) || !values.every(isPlainString)) {
      problems.push(`${key} must hold repository paths`);
      continue;
    }
    for (const p of values) {
      if (path.isAbsolute(p) || p.split(/[\\/]/).includes("..")) {
        problems.push(`${key} path must be relative to the repository, without ..: ${p}`);
      } else if (!existsSync(path.join(root, p))) problems.push(`${key} path does not exist: ${p}`);
    }
  }
  if (m.status === "measured" && m.evidence === undefined) {
    problems.push('status "measured" needs an evidence path');
  }
  return { problems, manifest: problems.length ? undefined : m };
}

/** @param {unknown} v */
function isPlainString(v) {
  return typeof v === "string" && v.length > 0;
}
