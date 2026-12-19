// Check the live site: every local link of the assembled site (_site/), fetched from the
// deployed copy. Run `npm run build` first (with the default base), then:
//   node scripts/check-live.mjs https://sonixz.github.io/rattle-lab/
// Exits 1 if any page or asset does not answer 200. Network needed.
// SPDX-License-Identifier: Apache-2.0
import { readFileSync, readdirSync, existsSync, statSync } from "node:fs";
import path from "node:path";
import { SITE_DIR } from "./lib/paths.mjs";
import { htmlLinks, classify, resolveLocal } from "./lib/links.mjs";

const base = (process.argv[2] || "").replace(/\/?$/, "/");
if (!/^https:\/\//.test(base)) {
  console.error("Usage: node scripts/check-live.mjs https://host/path/");
  process.exit(2);
}
if (!existsSync(SITE_DIR)) {
  console.error("No _site/ directory: run `npm run build` first.");
  process.exit(2);
}

/** @param {string} dir @returns {string[]} */
function walk(dir) {
  return readdirSync(dir, { withFileTypes: true }).flatMap((e) => {
    const full = path.join(dir, e.name);
    return e.isDirectory() ? walk(full) : e.name.endsWith(".html") ? [full] : [];
  });
}

/** @type {Set<string>} */
const urls = new Set();
for (const file of walk(SITE_DIR)) {
  urls.add(new URL(path.relative(SITE_DIR, file).split(path.sep).join("/"), base).href);
  for (const link of htmlLinks(readFileSync(file, "utf8"))) {
    if (classify(link) !== "local") continue;
    let { file: target } = resolveLocal(file, link, SITE_DIR);
    if (existsSync(target) && statSync(target).isDirectory())
      target = path.join(target, "index.html");
    const rel = path.relative(SITE_DIR, target).split(path.sep).join("/");
    if (rel.startsWith("..")) continue;
    urls.add(new URL(rel, base).href);
  }
}

let bad = 0;
for (const url of [...urls].sort()) {
  const res = await fetch(url, { redirect: "follow" });
  if (res.status !== 200) bad++;
  console.log(`${res.status} ${url}`);
}
console.log(`\n${urls.size} live URLs checked, ${bad} not 200.`);
process.exit(bad ? 1 : 0);
