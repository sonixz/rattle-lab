// SPDX-License-Identifier: Apache-2.0
import { test } from "node:test";
import assert from "node:assert/strict";
import {
  normalize,
  matchesQuery,
  matchesStatus,
  countLabel,
} from "../../public/assets/js/filter.js";

test("normalize lowercases, strips accents and collapses spaces", () => {
  assert.equal(normalize("  Éléphant   Ghost\n Field "), "elephant ghost field");
});

test("an empty query matches everything", () => {
  assert.equal(matchesQuery("anything", ""), true);
  assert.equal(matchesQuery("anything", "   "), true);
});

test("every query word must appear, in any order", () => {
  const text = "A counter and its invariants: ghost fields and models";
  assert.equal(matchesQuery(text, "ghost counter"), true);
  assert.equal(matchesQuery(text, "GHOST"), true);
  assert.equal(matchesQuery(text, "ghost axiom"), false);
});

test("status filter accepts 'all' and exact statuses only", () => {
  assert.equal(matchesStatus(["outlined", "not-run"], "all"), true);
  assert.equal(matchesStatus(["outlined", "not-run"], "not-run"), true);
  assert.equal(matchesStatus(["outlined"], "measured"), false);
  assert.equal(matchesStatus([], "measured"), false);
});

test("count label reads naturally", () => {
  assert.equal(countLabel(10, 10, "lab"), "Showing all 10 labs");
  assert.equal(countLabel(2, 10, "lab"), "Showing 2 of 10 labs");
  assert.equal(countLabel(1, 1, "term"), "Showing all 1 term");
});
