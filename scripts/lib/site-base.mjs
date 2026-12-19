// Base path helpers. GitHub Pages serves the site under /rattle-lab/ and answers any
// unknown path, at any depth, with 404.html: its relative links would then point into
// a folder that does not exist. The build makes them absolute for that one page.
// SPDX-License-Identifier: Apache-2.0
import { classify } from "./links.mjs";

/**
 * Normalise a base path to "/" or "/segment/.../".
 * @param {string | undefined} base
 * @returns {string}
 */
export function normalizeBase(base) {
  const parts = String(base || "")
    .split("/")
    .filter(Boolean);
  if (parts.some((p) => p === "." || p === ".." || !/^[\w.-]+$/.test(p))) {
    throw new Error(`Invalid site base path: ${base}`);
  }
  return parts.length ? `/${parts.join("/")}/` : "/";
}

/**
 * Make every relative href and src absolute under the base path.
 * External links, anchors, mailto: and already absolute paths are left as they are.
 * @param {string} html
 * @param {string} base  a normalised base path
 * @returns {string}
 */
export function absolutizeLinks(html, base) {
  return html.replace(/(\s(?:href|src)\s*=\s*")([^"]*)(")/g, (whole, pre, link, post) => {
    if (classify(link) !== "local" || link.startsWith("/")) return whole;
    return `${pre}${base}${link.replace(/^\.\//, "")}${post}`;
  });
}
