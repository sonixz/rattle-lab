// Unit tests for the base path helpers used to build 404.html.
// SPDX-License-Identifier: Apache-2.0
import { test } from "node:test";
import assert from "node:assert/strict";
import { normalizeBase, absolutizeLinks } from "../../scripts/lib/site-base.mjs";

test("normalizeBase gives / or /a/b/", () => {
  assert.equal(normalizeBase(undefined), "/");
  assert.equal(normalizeBase(""), "/");
  assert.equal(normalizeBase("/"), "/");
  assert.equal(normalizeBase("rattle-lab"), "/rattle-lab/");
  assert.equal(normalizeBase("/rattle-lab"), "/rattle-lab/");
  assert.equal(normalizeBase("/a//b/"), "/a/b/");
});

test("normalizeBase refuses path tricks", () => {
  assert.throws(() => normalizeBase("/../etc"));
  assert.throws(() => normalizeBase("/a b/"));
  assert.throws(() => normalizeBase('/x"onload="'));
});

test("absolutizeLinks rewrites only relative local links", () => {
  const html = [
    '<link rel="stylesheet" href="assets/css/site.css" />',
    '<a href="./learn.html">x</a>',
    '<a href="devlog/index.html">x</a>',
    '<img src="assets/img/mark.svg" alt="" />',
    '<a href="#main">skip</a>',
    '<a href="https://github.com/sonixz/rattle-lab">gh</a>',
    '<a href="/already.html">abs</a>',
    '<a href="mailto:x@example.org">m</a>',
  ].join("\n");
  const out = absolutizeLinks(html, "/rattle-lab/");
  assert.match(out, /href="\/rattle-lab\/assets\/css\/site\.css"/);
  assert.match(out, /href="\/rattle-lab\/learn\.html"/);
  assert.match(out, /href="\/rattle-lab\/devlog\/index\.html"/);
  assert.match(out, /src="\/rattle-lab\/assets\/img\/mark\.svg"/);
  assert.match(out, /href="#main"/);
  assert.match(out, /href="https:\/\/github\.com\/sonixz\/rattle-lab"/);
  assert.match(out, /href="\/already\.html"/);
  assert.match(out, /href="mailto:x@example\.org"/);
});

test("absolutizeLinks with the root base keeps links working locally", () => {
  assert.equal(absolutizeLinks('<a href="learn.html">', "/"), '<a href="/learn.html">');
});
