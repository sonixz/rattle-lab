// Deterministic checks on Mermaid blocks: the traps that break rendering on GitHub.
// Not a full parser. Mirrors the rules of loop0's lint_diagrams.
// SPDX-License-Identifier: Apache-2.0

export const KNOWN_TYPES = [
  "flowchart",
  "graph",
  "sequenceDiagram",
  "classDiagram",
  "stateDiagram",
  "stateDiagram-v2",
  "erDiagram",
  "journey",
  "gantt",
  "pie",
  "mindmap",
  "timeline",
  "quadrantChart",
  "gitGraph",
  "C4Context",
  "C4Container",
  "block-beta",
  "architecture-beta",
];

/**
 * @param {string} md
 * @returns {string[]} the content of each ```mermaid block
 */
export function mermaidBlocks(md) {
  const out = [];
  const re = /```mermaid\n([\s\S]*?)```/g;
  let m;
  while ((m = re.exec(md))) out.push(m[1]);
  return out;
}

/**
 * @param {string} block
 * @returns {string[]} problems found
 */
export function lintBlock(block) {
  const problems = [];
  // Optional YAML frontmatter (---\ntitle: ...\n---) comes before the diagram type.
  const body = block.replace(/^\s*---\n[\s\S]*?\n---\n/, "");
  const lines = body.split("\n").filter((l) => l.trim() && !l.trim().startsWith("%%"));
  const first = (lines[0] || "").trim().split(/\s+/)[0];
  if (!KNOWN_TYPES.includes(first)) problems.push(`unknown diagram type "${first}"`);
  if (first === "sequenceDiagram") {
    for (const line of lines) {
      const msg = /-[->x)]+[+-]?\s*[^:]+:(.*)$/.exec(line);
      if (msg && /[;#]/.test(msg[1]))
        problems.push(`";" or "#" in sequence message: ${line.trim()}`);
    }
  }
  for (const line of lines) {
    if ((line.match(/"/g) || []).length % 2) problems.push(`unbalanced quotes: ${line.trim()}`);
    const stripped = line.replace(/"[^"]*"/g, "");
    for (const [o, c] of [
      ["[", "]"],
      ["(", ")"],
      ["{", "}"],
    ]) {
      if (stripped.split(o).length !== stripped.split(c).length)
        problems.push(`unbalanced ${o}${c}: ${line.trim()}`);
    }
    if (/<(?!br\s*\/?>)[a-z][^>]*>/i.test(line)) problems.push(`HTML in label: ${line.trim()}`);
  }
  return problems;
}
