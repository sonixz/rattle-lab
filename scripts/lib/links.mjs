// Link extraction and resolution helpers, shared by check-links and its tests.
// SPDX-License-Identifier: Apache-2.0
import path from "node:path";

/**
 * Extract href and src values from HTML.
 * @param {string} html
 * @returns {string[]}
 */
export function htmlLinks(html) {
  const out = [];
  const re = /\s(?:href|src)\s*=\s*"([^"]*)"/g;
  let m;
  while ((m = re.exec(html))) out.push(m[1]);
  return out;
}

/**
 * Extract the ids defined in an HTML document.
 * @param {string} html
 * @returns {Set<string>}
 */
export function htmlIds(html) {
  const ids = new Set();
  const re = /\sid\s*=\s*"([^"]+)"/g;
  let m;
  while ((m = re.exec(html))) ids.add(m[1]);
  return ids;
}

/**
 * Extract Markdown inline link targets, ignoring fenced code blocks.
 * @param {string} md
 * @returns {string[]}
 */
export function markdownLinks(md) {
  const text = md.replace(/```[\s\S]*?```/g, "").replace(/`[^`\n]*`/g, "");
  const out = [];
  const re = /\]\(([^)\s]+)(?:\s+"[^"]*")?\)/g;
  let m;
  while ((m = re.exec(text))) out.push(m[1]);
  return out;
}

/**
 * GitHub-style heading slugs for a Markdown document.
 * @param {string} md
 * @returns {Set<string>}
 */
export function markdownAnchors(md) {
  const text = md.replace(/```[\s\S]*?```/g, "");
  const slugs = new Set();
  const counts = new Map();
  for (const line of text.split("\n")) {
    const h = /^#{1,6}\s+(.*)$/.exec(line);
    if (!h) continue;
    let slug = h[1]
      .trim()
      .toLowerCase()
      .replace(/<[^>]+>/g, "")
      .replace(/[^\p{L}\p{N}\s_-]/gu, "")
      .replace(/\s/g, "-");
    const n = counts.get(slug) || 0;
    counts.set(slug, n + 1);
    if (n > 0) slug = `${slug}-${n}`;
    slugs.add(slug);
  }
  return slugs;
}

/**
 * Classify a link: external links are not followed by the checker.
 * @param {string} link
 * @returns {"external" | "anchor" | "local" | "skip"}
 */
export function classify(link) {
  if (/^(https?:)?\/\//i.test(link)) return "external";
  if (/^(mailto|tel|javascript|data):/i.test(link)) return "skip";
  if (link.startsWith("#")) return "anchor";
  return "local";
}

/**
 * Resolve a local link relative to the file that contains it.
 * @param {string} fromFile absolute path of the containing file
 * @param {string} link
 * @param {string} rootDir absolute root used for links starting with "/"
 * @returns {{ file: string, hash: string }}
 */
export function resolveLocal(fromFile, link, rootDir) {
  const [rawPath, hash = ""] = link.split("#");
  const clean = decodeURIComponent(rawPath.split("?")[0]);
  const base = clean.startsWith("/") ? rootDir : path.dirname(fromFile);
  const file = clean === "" ? fromFile : path.join(base, clean);
  return { file, hash };
}
