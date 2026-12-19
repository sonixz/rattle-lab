// Measure how fast and how long the site's pages are, in a real Chromium, cold cache.
// Also records scroll smoothness (p95 frame interval and share of frames over 34 ms
// while scrolling). Two profiles: desktop (no throttling) and mobile (Pixel 7, Lighthouse-like throttling:
// 150 ms RTT, 1.6 Mbit/s down, 750 kbit/s up, CPU 4x slower). Median of N runs per page.
// Usage: node scripts/measure-perf.mjs BASE_URL [--runs 5] [--out file.json] [page ...]
//   node scripts/measure-perf.mjs https://sonixz.github.io/rattle-lab/ --out evidence/perf/x.json
// SPDX-License-Identifier: Apache-2.0
import { chromium, devices } from "@playwright/test";
import { writeFileSync, mkdirSync } from "node:fs";
import path from "node:path";

const args = process.argv.slice(2);
const base = (args.shift() || "").replace(/\/?$/, "/");
if (!/^https?:\/\//.test(base)) {
  console.error("Usage: node scripts/measure-perf.mjs BASE_URL [--runs N] [--out FILE] [page ...]");
  process.exit(2);
}
let runs = 5;
let out = "";
/** @type {string[]} */
const pages = [];
for (let i = 0; i < args.length; i++) {
  if (args[i] === "--runs") runs = Number(args[++i]);
  else if (args[i] === "--out") out = args[++i];
  else pages.push(args[i]);
}
if (!pages.length) pages.push("", "learn.html", "concepts.html", "evidence.html");

const PROFILES = {
  desktop: { context: { viewport: { width: 1366, height: 900 } }, throttle: null },
  mobile: {
    context: { ...devices["Pixel 7"] },
    throttle: { latency: 150, down: (1.6 * 1024 * 1024) / 8, up: (750 * 1024) / 8, cpu: 4 },
  },
};

/** @param {number[]} xs */
const median = (xs) => {
  const s = [...xs].sort((a, b) => a - b);
  return s[Math.floor(s.length / 2)];
};

const browser = await chromium.launch();
/** @type {Record<string, any>} */
const results = {};
for (const [name, profile] of Object.entries(PROFILES)) {
  for (const page of pages) {
    /** @type {Record<string, number>[]} */
    const samples = [];
    for (let r = 0; r < runs; r++) {
      const context = await browser.newContext(profile.context);
      const tab = await context.newPage();
      const cdp = await context.newCDPSession(tab);
      await cdp.send("Network.enable");
      await cdp.send("Network.setCacheDisabled", { cacheDisabled: true });
      let bytes = 0;
      let requests = 0;
      cdp.on("Network.loadingFinished", (e) => {
        bytes += e.encodedDataLength;
        requests++;
      });
      if (profile.throttle) {
        const t = profile.throttle;
        await cdp.send("Network.emulateNetworkConditions", {
          offline: false,
          latency: t.latency,
          downloadThroughput: t.down,
          uploadThroughput: t.up,
        });
        await cdp.send("Emulation.setCPUThrottlingRate", { rate: t.cpu });
      }
      await tab.addInitScript(() => {
        // @ts-ignore
        window.__lcp = 0;
        new PerformanceObserver((list) => {
          for (const e of list.getEntries()) {
            // @ts-ignore
            window.__lcp = e.startTime;
          }
        }).observe({ type: "largest-contentful-paint", buffered: true });
      });
      await tab.goto(new URL(page, base).href, { waitUntil: "load" });
      await tab.waitForTimeout(300);
      const m = await tab.evaluate(() => {
        const nav = /** @type {PerformanceNavigationTiming} */ (
          performance.getEntriesByType("navigation")[0]
        );
        const fcp = performance.getEntriesByName("first-contentful-paint")[0];
        const main = document.querySelector("main");
        return {
          ttfbMs: nav.responseStart,
          fcpMs: fcp ? fcp.startTime : -1,
          // @ts-ignore
          lcpMs: window.__lcp,
          domContentLoadedMs: nav.domContentLoadedEventEnd,
          loadMs: nav.loadEventEnd,
          domNodes: document.getElementsByTagName("*").length,
          words: (main ? main.innerText : document.body.innerText).split(/\s+/).filter(Boolean)
            .length,
          screens: document.documentElement.scrollHeight / window.innerHeight,
        };
      });
      // Scroll smoothness: scroll the page for about 2 s and record frame intervals.
      const scroll = await tab.evaluate(
        () =>
          new Promise((resolve) => {
            /** @type {number[]} */
            const frames = [];
            let last = performance.now();
            const start = last;
            const step = () => {
              const now = performance.now();
              frames.push(now - last);
              last = now;
              window.scrollBy(0, 40);
              if (now - start < 2000) requestAnimationFrame(step);
              else {
                const sorted = [...frames].sort((a, b) => a - b);
                resolve({
                  scrollP95FrameMs: sorted[Math.floor(sorted.length * 0.95)],
                  scrollSlowFramePct: (100 * frames.filter((f) => f > 34).length) / frames.length,
                });
              }
            };
            requestAnimationFrame(step);
          }),
      );
      samples.push({
        ...m,
        .../** @type {Record<string, number>} */ (scroll),
        transferKB: bytes / 1024,
        requests,
      });
      await context.close();
    }
    /** @type {Record<string, number>} */
    const med = {};
    for (const key of Object.keys(samples[0])) {
      med[key] = Math.round(median(samples.map((s) => s[key])) * 10) / 10;
    }
    results[`${name} ${page || "index"}`] = med;
    console.log(name.padEnd(8), (page || "index").padEnd(16), JSON.stringify(med));
  }
}
await browser.close();

if (out) {
  mkdirSync(path.dirname(out), { recursive: true });
  const record = {
    base,
    date: new Date().toISOString(),
    runsPerPage: runs,
    chromium: chromium.name(),
    profiles: {
      desktop: "1366x900, no throttling, cache disabled",
      mobile: "Pixel 7, 150 ms RTT, 1.6 Mbit/s down, 750 kbit/s up, CPU 4x, cache disabled",
    },
    medians: results,
  };
  writeFileSync(out, JSON.stringify(record, null, 2) + "\n");
  console.log(`Saved ${out}`);
}
