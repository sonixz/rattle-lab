// SPDX-License-Identifier: Apache-2.0
import { test } from "node:test";
import assert from "node:assert/strict";
import path from "node:path";
import {
  htmlLinks,
  htmlIds,
  markdownLinks,
  markdownAnchors,
  classify,
  resolveLocal,
} from "../../scripts/lib/links.mjs";

test("htmlLinks finds href and src values", () => {
  const html = '<a href="learn.html#lab-01">x</a><img src="a.svg" alt=""><link href="s.css">';
  assert.deepEqual(htmlLinks(html), ["learn.html#lab-01", "a.svg", "s.css"]);
});

test("htmlIds collects ids", () => {
  assert.deepEqual([...htmlIds('<h2 id="a">x</h2><div id="b-2"></div>')], ["a", "b-2"]);
});

test("markdownLinks ignores code blocks and inline code", () => {
  const md =
    'See [a](docs/a.md) and `[b](nope.md)`.\n```\n[c](nope2.md)\n```\n[d](https://x.org "t")';
  assert.deepEqual(markdownLinks(md), ["docs/a.md", "https://x.org"]);
});

test("markdownAnchors follows GitHub slug rules, including duplicates", () => {
  const md =
    "# Hello, World!\n## Types & ownership\n## Types & ownership\n```\n# not a heading\n```";
  const a = markdownAnchors(md);
  assert.ok(a.has("hello-world"));
  assert.ok(a.has("types--ownership"));
  assert.ok(a.has("types--ownership-1"));
  assert.ok(!a.has("not-a-heading"));
});

test("classify separates external, anchors and local links", () => {
  assert.equal(classify("https://github.com"), "external");
  assert.equal(classify("//cdn.example"), "external");
  assert.equal(classify("#top"), "anchor");
  assert.equal(classify("mailto:a@b.c"), "skip");
  assert.equal(classify("docs/x.md"), "local");
});

test("resolveLocal handles relative, root-relative and same-file anchors", () => {
  const root = path.resolve("/site");
  const from = path.join(root, "devlog", "index.html");
  assert.deepEqual(resolveLocal(from, "../learn.html#lab-00", root), {
    file: path.join(root, "learn.html"),
    hash: "lab-00",
  });
  assert.equal(resolveLocal(from, "/evidence.html", root).file, path.join(root, "evidence.html"));
  assert.equal(resolveLocal(from, "#x", root).file, from);
});
