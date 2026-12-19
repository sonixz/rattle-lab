// Shared paths for the lab's scripts.
// SPDX-License-Identifier: Apache-2.0
import { fileURLToPath } from "node:url";
import path from "node:path";

export const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..", "..");
export const PUBLIC_DIR = path.join(ROOT, "public");
export const DEVLOG_DIR = path.join(ROOT, "devlog");
export const SITE_DIR = path.join(ROOT, "_site");
