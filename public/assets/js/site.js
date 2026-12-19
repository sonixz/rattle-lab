// Progressive enhancement only: every page works without JavaScript.
// SPDX-License-Identifier: Apache-2.0
import { matchesQuery, matchesStatus, countLabel } from "./filter.js";

/* Navigation toggle on small screens. */
const toggle = /** @type {HTMLButtonElement | null} */ (document.querySelector(".nav-toggle"));
const nav = document.getElementById("site-nav");
if (toggle && nav) {
  toggle.addEventListener("click", () => {
    const open = toggle.getAttribute("aria-expanded") !== "true";
    toggle.setAttribute("aria-expanded", String(open));
    nav.classList.toggle("is-open", open);
  });
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") {
      toggle.setAttribute("aria-expanded", "false");
      nav.classList.remove("is-open");
      toggle.focus();
    }
  });
}

/**
 * Wire a search box (and optional status select) to a list of items.
 * @param {object} options
 * @param {string} options.input selector of the text input
 * @param {string} [options.select] selector of the status select
 * @param {string} options.items selector of the filterable items
 * @param {string} options.count selector of the live result count
 * @param {string} options.empty selector of the "no result" message
 * @param {string} options.noun singular noun for the count
 */
function wireFilter({ input, select, items, count, empty, noun }) {
  const box = /** @type {HTMLInputElement | null} */ (document.querySelector(input));
  const sel = select
    ? /** @type {HTMLSelectElement | null} */ (document.querySelector(select))
    : null;
  const list = /** @type {HTMLElement[]} */ ([...document.querySelectorAll(items)]);
  const counter = document.querySelector(count);
  const none = /** @type {HTMLElement | null} */ (document.querySelector(empty));
  if (!box || list.length === 0) return;

  const apply = () => {
    let shown = 0;
    for (const item of list) {
      const statuses = (item.dataset.status || "").split(" ").filter(Boolean);
      const ok =
        matchesQuery(item.textContent || "", box.value) &&
        matchesStatus(statuses, sel ? sel.value : "all");
      item.hidden = !ok;
      if (ok) shown++;
    }
    if (counter) counter.textContent = countLabel(shown, list.length, noun);
    if (none) none.hidden = shown !== 0;
  };

  box.addEventListener("input", apply);
  sel?.addEventListener("change", apply);

  const params = new URLSearchParams(location.search);
  const q = params.get("q");
  if (q) box.value = q;
  apply();
}

wireFilter({
  input: "#lab-search",
  select: "#lab-status",
  items: ".lab",
  count: "#lab-count",
  empty: "#lab-empty",
  noun: "lab",
});

wireFilter({
  input: "#term-search",
  items: ".term",
  count: "#term-count",
  empty: "#term-empty",
  noun: "term",
});

// Progressive disclosure: a link to a lab (learn.html#lab-05) opens that lab's details.
function openTarget() {
  const target = location.hash ? document.getElementById(location.hash.slice(1)) : null;
  const details = target?.querySelector("details.lab-more");
  if (details instanceof HTMLDetailsElement) details.open = true;
}
openTarget();
window.addEventListener("hashchange", openTarget);
