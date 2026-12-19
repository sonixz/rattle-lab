// Playwright configuration: the smoke test drives the real assembled site in Chromium.
// Local by default (a preview server on 127.0.0.1:4173). To check the live site:
//   PLAYWRIGHT_BASE_URL=https://sonixz.github.io/rattle-lab/ npx playwright test
// SPDX-License-Identifier: Apache-2.0
import { defineConfig, devices } from "@playwright/test";

const live = process.env.PLAYWRIGHT_BASE_URL;
const baseURL = live ? live.replace(/\/?$/, "/") : "http://127.0.0.1:4173/";

export default defineConfig({
  testDir: "tests/e2e",
  fullyParallel: true,
  reporter: [["list"]],
  use: { baseURL },
  webServer: live
    ? undefined
    : {
        command: "node scripts/serve.mjs 4173",
        url: baseURL,
        reuseExistingServer: !process.env.CI,
      },
  projects: [
    { name: "desktop", use: { ...devices["Desktop Chrome"] } },
    { name: "mobile", use: { ...devices["Pixel 7"] } },
  ],
});
