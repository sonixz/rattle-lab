// SPDX-License-Identifier: Apache-2.0
import { test } from "node:test";
import assert from "node:assert/strict";
import { mermaidBlocks, lintBlock } from "../../scripts/lib/mermaid.mjs";

test("mermaidBlocks extracts only mermaid fences", () => {
  const md = "```mermaid\nflowchart LR\n  A --> B\n```\n```js\nx\n```";
  assert.deepEqual(mermaidBlocks(md), ["flowchart LR\n  A --> B\n"]);
});

test("a valid flowchart passes", () => {
  assert.deepEqual(lintBlock('flowchart LR\n  A["Start (here)"] --> B{Ready?}\n'), []);
});

test("unknown diagram types are reported", () => {
  assert.match(lintBlock("flowchrt LR\n A --> B")[0], /unknown diagram type/);
});

test("semicolons in sequence messages are reported", () => {
  const p = lintBlock("sequenceDiagram\n  A->>B: build; then test\n");
  assert.ok(p.some((x) => x.includes("sequence message")));
});

test("unbalanced brackets and HTML labels are reported", () => {
  assert.ok(lintBlock("flowchart LR\n  A[open --> B").some((x) => x.includes("unbalanced")));
  assert.ok(lintBlock("flowchart LR\n  A[<b>x</b>] --> B").some((x) => x.includes("HTML")));
  assert.deepEqual(lintBlock("flowchart LR\n  A[line<br/>two] --> B"), []);
});

test("YAML frontmatter with a title is accepted", () => {
  assert.deepEqual(lintBlock("---\ntitle: Learning path\n---\nflowchart LR\n  A --> B\n"), []);
});
