// Pure filtering helpers for the lab list and the glossary.
// Kept free of DOM access so they can be unit-tested with node:test.
// SPDX-License-Identifier: Apache-2.0

/**
 * Lower-case, strip accents and collapse whitespace.
 * @param {string} text
 * @returns {string}
 */
export function normalize(text) {
  return text
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase()
    .replace(/\s+/g, " ")
    .trim();
}

/**
 * True when every word of the query appears in the text.
 * @param {string} text
 * @param {string} query
 * @returns {boolean}
 */
export function matchesQuery(text, query) {
  const words = normalize(query).split(" ").filter(Boolean);
  if (words.length === 0) return true;
  const hay = normalize(text);
  return words.every((w) => hay.includes(w));
}

/**
 * True when an item with the given statuses passes the status filter.
 * @param {string[]} statuses statuses carried by the item
 * @param {string} wanted "all" or one status
 * @returns {boolean}
 */
export function matchesStatus(statuses, wanted) {
  return wanted === "all" || statuses.includes(wanted);
}

/**
 * Human-readable result count.
 * @param {number} shown
 * @param {number} total
 * @param {string} noun singular noun
 * @returns {string}
 */
export function countLabel(shown, total, noun) {
  const plural = total === 1 ? noun : `${noun}s`;
  return shown === total
    ? `Showing all ${total} ${plural}`
    : `Showing ${shown} of ${total} ${plural}`;
}
