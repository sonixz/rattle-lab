// SPDX-License-Identifier: Apache-2.0
// The blog's rules (docs/pages-blog-plan.md): every note has a date, a status line and sources,
// and no page of the site carries audio, video or a video host's frame.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readdirSync, readFileSync } from "node:fs";
import path from "node:path";
import { PUBLIC_DIR } from "../../scripts/lib/paths.mjs";

const BLOG = path.join(PUBLIC_DIR, "blog");
const notes = readdirSync(BLOG).filter((name) => /^\d{4}-\d{2}-\d{2}-[a-z0-9-]+\.html$/.test(name));

/**
 * @param {string} dir
 * @returns {string[]}
 */
function htmlFiles(dir) {
  return readdirSync(dir, { withFileTypes: true }).flatMap((entry) => {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) return htmlFiles(full);
    return entry.name.endsWith(".html") ? [full] : [];
  });
}

test("the blog has at least one note, listed on its index", () => {
  assert.ok(notes.length >= 1);
  const index = readFileSync(path.join(BLOG, "index.html"), "utf8");
  for (const name of notes) assert.ok(index.includes(`href="${name}"`), `${name} not listed`);
});

for (const name of notes) {
  test(`note ${name} has its date, a status line and sources`, () => {
    const html = readFileSync(path.join(BLOG, name), "utf8");
    assert.ok(html.includes(name.slice(0, 10)), "date of the file name not in the page");
    assert.match(html, /<strong>Status:<\/strong>/);
    assert.match(html, /<h2 id="sources">Sources<\/h2>/);
  });
}

test("no page carries audio, video or a video host's frame", () => {
  for (const file of htmlFiles(PUBLIC_DIR)) {
    const html = readFileSync(file, "utf8");
    assert.doesNotMatch(html, /<(video|audio)\b/i, file);
    assert.doesNotMatch(html, /<iframe\b/i, file);
    assert.doesNotMatch(html, /\.(mp4|webm|mov|mp3|wav|m4a)\b/i, file);
  }
});
