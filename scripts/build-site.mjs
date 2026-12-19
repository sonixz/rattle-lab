// Assemble the static site: public/ becomes the root, devlog/ is copied to /devlog/.
// No bundler. One transformation: 404.html gets absolute links under SITE_BASE
// (default "/"; the Pages workflow sets it to the project path, e.g. /rattle-lab/),
// because the host serves it at whatever depth the missing URL had.
// Usage: SITE_BASE=/rattle-lab/ node scripts/build-site.mjs
// SPDX-License-Identifier: Apache-2.0
import { cpSync, rmSync, mkdirSync, writeFileSync, readFileSync } from "node:fs";
import path from "node:path";
import { PUBLIC_DIR, DEVLOG_DIR, SITE_DIR } from "./lib/paths.mjs";
import { normalizeBase, absolutizeLinks } from "./lib/site-base.mjs";

const base = normalizeBase(process.env.SITE_BASE);

rmSync(SITE_DIR, { recursive: true, force: true });
mkdirSync(SITE_DIR, { recursive: true });
cpSync(PUBLIC_DIR, SITE_DIR, { recursive: true });
cpSync(DEVLOG_DIR, path.join(SITE_DIR, "devlog"), { recursive: true });

const notFound = path.join(SITE_DIR, "404.html");
writeFileSync(notFound, absolutizeLinks(readFileSync(notFound, "utf8"), base));

// GitHub Pages: serve files as they are, without Jekyll processing.
writeFileSync(path.join(SITE_DIR, ".nojekyll"), "");
console.log(
  `Site assembled in ${path.relative(process.cwd(), SITE_DIR) || SITE_DIR}/ (base ${base})`,
);
