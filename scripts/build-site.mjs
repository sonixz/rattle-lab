// Assemble the static site: public/ becomes the root, devlog/ is copied to /devlog/.
// No bundler and no transformation: what is in public/ is what is served.
// SPDX-License-Identifier: Apache-2.0
import { cpSync, rmSync, mkdirSync, writeFileSync } from "node:fs";
import path from "node:path";
import { PUBLIC_DIR, DEVLOG_DIR, SITE_DIR } from "./lib/paths.mjs";

rmSync(SITE_DIR, { recursive: true, force: true });
mkdirSync(SITE_DIR, { recursive: true });
cpSync(PUBLIC_DIR, SITE_DIR, { recursive: true });
cpSync(DEVLOG_DIR, path.join(SITE_DIR, "devlog"), { recursive: true });
// GitHub Pages: serve files as they are, without Jekyll processing.
writeFileSync(path.join(SITE_DIR, ".nojekyll"), "");
console.log(`Site assembled in ${path.relative(process.cwd(), SITE_DIR) || SITE_DIR}/`);
