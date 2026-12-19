// Lint every Mermaid block in the repository's Markdown files.
// SPDX-License-Identifier: Apache-2.0
import { readFileSync, readdirSync } from "node:fs";
import path from "node:path";
import { ROOT } from "./lib/paths.mjs";
import { mermaidBlocks, lintBlock } from "./lib/mermaid.mjs";

const SKIP = new Set([
  "node_modules",
  ".git",
  "_site",
  "loops",
  "test-results",
  "playwright-report",
]);

/** @param {string} dir @returns {string[]} */
function walk(dir) {
  /** @type {string[]} */
  const out = [];
  for (const e of readdirSync(dir, { withFileTypes: true })) {
    if (SKIP.has(e.name)) continue;
    const full = path.join(dir, e.name);
    if (e.isDirectory()) out.push(...walk(full));
    else if (e.name.endsWith(".md")) out.push(full);
  }
  return out;
}

let blocks = 0;
/** @type {string[]} */
const problems = [];
for (const file of walk(ROOT)) {
  const md = readFileSync(file, "utf8");
  mermaidBlocks(md).forEach((block, i) => {
    blocks++;
    for (const p of lintBlock(block)) problems.push(`${path.relative(ROOT, file)} #${i + 1}: ${p}`);
  });
}
console.log(`Checked ${blocks} Mermaid block(s).`);
if (problems.length) {
  for (const p of problems) console.error(`  - ${p}`);
  process.exit(1);
}
console.log("No Mermaid problems found.");
