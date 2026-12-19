// A tiny static server for local preview of _site/ (no dependencies).
// Usage: node scripts/serve.mjs [port]   (default 4173, bound to 127.0.0.1)
// SPDX-License-Identifier: Apache-2.0
import { createServer } from "node:http";
import { readFile, stat } from "node:fs/promises";
import path from "node:path";
import { SITE_DIR } from "./lib/paths.mjs";

const TYPES = /** @type {Record<string, string>} */ ({
  ".html": "text/html; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "text/javascript; charset=utf-8",
  ".svg": "image/svg+xml",
  ".png": "image/png",
  ".json": "application/json; charset=utf-8",
  ".txt": "text/plain; charset=utf-8",
  ".ico": "image/x-icon",
  ".webmanifest": "application/manifest+json",
});

const port = Number(process.argv[2] || process.env.PORT || 4173);

/** @param {string} urlPath */
function resolveSafe(urlPath) {
  const clean = decodeURIComponent(urlPath.split("?")[0].split("#")[0]);
  const full = path.normalize(path.join(SITE_DIR, clean));
  if (!full.startsWith(SITE_DIR)) return null;
  return full;
}

const server = createServer(async (req, res) => {
  let file = resolveSafe(req.url || "/");
  try {
    if (!file) throw new Error("outside");
    const info = await stat(file).catch(() => null);
    if (info && info.isDirectory()) file = path.join(file, "index.html");
    const body = await readFile(file);
    res.writeHead(200, { "content-type": TYPES[path.extname(file)] || "application/octet-stream" });
    res.end(body);
  } catch {
    const body = await readFile(path.join(SITE_DIR, "404.html")).catch(() => "Not found");
    res.writeHead(404, { "content-type": "text/html; charset=utf-8" });
    res.end(body);
  }
});

server.listen(port, "127.0.0.1", () => {
  console.log(`Rattle Lab preview: http://127.0.0.1:${port}/`);
});
