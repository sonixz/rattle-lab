// Check every local link in the assembled site (_site/) and in the repository's Markdown.
// External links are listed, and fetched only with --external (network needed).
// Usage: node scripts/check-links.mjs [--external]
// SPDX-License-Identifier: Apache-2.0
import { readFileSync, existsSync, statSync, readdirSync } from "node:fs";
import path from "node:path";
import { ROOT, SITE_DIR } from "./lib/paths.mjs";
import {
  htmlLinks,
  htmlIds,
  markdownLinks,
  markdownAnchors,
  classify,
  resolveLocal,
} from "./lib/links.mjs";

const SKIP_DIRS = new Set(["node_modules", ".git", "_site", "test-results", "playwright-report"]);

/** @param {string} dir @param {string} ext @param {boolean} skip @returns {string[]} */
function walk(dir, ext, skip) {
  /** @type {string[]} */
  const out = [];
  for (const entry of readdirSync(dir, { withFileTypes: true })) {
    if (skip && SKIP_DIRS.has(entry.name)) continue;
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) out.push(...walk(full, ext, skip));
    else if (entry.name.endsWith(ext)) out.push(full);
  }
  return out;
}

/** @type {string[]} */
const problems = [];
/** @type {Set<string>} */
const external = new Set();
let checked = 0;

/** @param {string} file */
function targetFile(file) {
  if (existsSync(file) && statSync(file).isDirectory()) {
    for (const name of ["index.html", "README.md"]) {
      const candidate = path.join(file, name);
      if (existsSync(candidate)) return candidate;
    }
  }
  return file;
}

// 1. The assembled site.
if (!existsSync(SITE_DIR)) {
  console.error("No _site/ directory: run `npm run build` first.");
  process.exit(1);
}
for (const file of walk(SITE_DIR, ".html", false)) {
  const html = readFileSync(file, "utf8");
  for (const link of htmlLinks(html)) {
    const kind = classify(link);
    checked++;
    if (kind === "external") external.add(link);
    if (kind === "external" || kind === "skip") continue;
    const { file: target, hash } = resolveLocal(file, link, SITE_DIR);
    const real = targetFile(target);
    if (!existsSync(real)) {
      problems.push(`${path.relative(ROOT, file)}: missing ${link}`);
      continue;
    }
    if (hash && real.endsWith(".html") && !htmlIds(readFileSync(real, "utf8")).has(hash)) {
      problems.push(`${path.relative(ROOT, file)}: missing anchor ${link}`);
    }
  }
}

// 2. Markdown in the repository.
for (const file of walk(ROOT, ".md", true)) {
  const md = readFileSync(file, "utf8");
  for (const link of markdownLinks(md)) {
    const kind = classify(link);
    checked++;
    if (kind === "external") external.add(link);
    if (kind === "external" || kind === "skip") continue;
    const { file: target, hash } = resolveLocal(file, link, ROOT);
    const real = targetFile(target);
    if (!existsSync(real)) {
      problems.push(`${path.relative(ROOT, file)}: missing ${link}`);
      continue;
    }
    if (hash && real.endsWith(".md") && !markdownAnchors(readFileSync(real, "utf8")).has(hash)) {
      problems.push(`${path.relative(ROOT, file)}: missing anchor ${link}`);
    }
  }
}

// 3. Optional: external links.
if (process.argv.includes("--external")) {
  for (const url of [...external].sort()) {
    try {
      const res = await fetch(url, { method: "GET", redirect: "follow" });
      if (res.status >= 400) problems.push(`external ${res.status}: ${url}`);
      else console.log(`  ${res.status} ${url}`);
    } catch (err) {
      problems.push(`external error: ${url} (${err instanceof Error ? err.message : err})`);
    }
  }
}

console.log(
  `Checked ${checked} links (${external.size} distinct external, not fetched unless --external).`,
);
if (problems.length) {
  console.error(`${problems.length} broken link(s):`);
  for (const p of problems) console.error(`  - ${p}`);
  process.exit(1);
}
console.log("All local links and anchors resolve.");
