// End-to-end smoke test of the assembled site, through a real browser.
// SPDX-License-Identifier: Apache-2.0
import { test, expect } from "@playwright/test";
import { AxeBuilder } from "@axe-core/playwright";

// The site under test: the local preview, or the live site (see playwright.config.mjs).
const BASE = (process.env.PLAYWRIGHT_BASE_URL || "http://127.0.0.1:4173/").replace(/\/?$/, "/");

const PAGES = [
  "index.html",
  "episodes.html",
  "experiments.html",
  "watch.html",
  "about.html",
  "learn.html",
  "concepts.html",
  "evidence.html",
  "research.html",
  "roadmap.html",
  "blog/index.html",
  "blog/2026-12-21-one-rule-three-checks.html",
  "devlog/index.html",
  "devlog/loop-001.html",
  "devlog/loop-002.html",
  "devlog/loop-003.html",
  "devlog/loop-004.html",
  "devlog/loop-005.html",
  "devlog/loop-006.html",
  "devlog/loop-006a.html",
  "devlog/loop-007.html",
  "devlog/loop-008.html",
  "devlog/loop-009.html",
  "404.html",
];

for (const url of PAGES) {
  test(`${url} loads cleanly, fits the screen and passes axe`, async ({ page }) => {
    /** @type {string[]} */
    const errors = [];
    page.on("pageerror", (e) => errors.push(e.message));
    page.on("console", (m) => m.type() === "error" && errors.push(m.text()));
    /** @type {string[]} */
    const outside = [];
    page.on("request", (r) => {
      if (!r.url().startsWith(BASE)) outside.push(r.url());
    });

    const res = await page.goto(url);
    expect(res?.status()).toBe(200);
    await expect(page.locator("h1")).toHaveCount(1);
    await expect(page).toHaveTitle(/Rattle Lab/);

    const overflow = await page.evaluate(
      () => document.documentElement.scrollWidth - document.documentElement.clientWidth,
    );
    expect(overflow, "no horizontal scrolling").toBeLessThanOrEqual(1);

    const axe = await new AxeBuilder({ page })
      .withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"])
      .analyze();
    expect(axe.violations.map((v) => `${v.id}: ${v.nodes.length} node(s)`)).toEqual([]);

    expect(errors).toEqual([]);
    expect(outside, "no external requests").toEqual([]);
  });
}

test("a newcomer goes from the home page to a lab's objectives", async ({ page, isMobile }) => {
  await page.goto("index.html");
  await page.locator("footer").getByRole("link", { name: "Ten labs" }).click();
  await expect(page).toHaveURL(/learn\.html$/);
  await expect(page.getByRole("heading", { level: 1 })).toHaveText(/Ten labs/);
  // Progressive disclosure: the detail is one click away.
  const details = page.locator("#lab-00 details.lab-more");
  await expect(details).not.toHaveAttribute("open", "");
  await details.locator("summary").click();
  await expect(
    page.locator("#lab-00").getByRole("heading", { name: "You will learn" }),
  ).toBeVisible();

  // A link to a lab opens that lab.
  await page.goto("learn.html#lab-05");
  await expect(page.locator("#lab-05")).toBeInViewport();
  await expect(page.locator("#lab-05 details.lab-more")).toHaveAttribute("open", "");

  // Measured and planned are told apart.
  await expect(page.locator("#lab-00 .status.measured").first()).toBeVisible();
  await expect(page.locator("#lab-05 .status.not-run")).toBeVisible();

  if (isMobile) {
    const toggle = page.getByRole("button", { name: "Menu" });
    await expect(toggle).toHaveAttribute("aria-expanded", "false");
    await toggle.click();
    await expect(toggle).toHaveAttribute("aria-expanded", "true");
    await page
      .getByRole("navigation", { name: "Main" })
      .getByRole("link", { name: "Blog" })
      .click();
  } else {
    await page
      .getByRole("navigation", { name: "Main" })
      .getByRole("link", { name: "Blog" })
      .click();
  }
  await expect(page).toHaveURL(/blog\/index\.html$/);
  await page.getByRole("link", { name: "experiment records" }).click();
  await expect(page).toHaveURL(/experiments\.html$/);
  await expect(
    page.getByRole("heading", { level: 2, name: /Can this machine build Rattle/ }),
  ).toBeVisible();
});

test("the lab filter narrows by words and by status", async ({ page }) => {
  await page.goto("learn.html");
  const count = page.locator("#lab-count");
  await expect(count).toHaveText("Showing all 10 labs");

  await page.getByLabel("Search the labs").fill("ghost");
  await expect(count).toHaveText(/Showing [1-9] of 10 labs/);
  await expect(page.locator("#lab-05")).toBeVisible();
  await expect(page.locator("#lab-00")).toBeHidden();

  await page.getByLabel("Search the labs").fill("");
  await page.getByLabel("Status").selectOption("measured");
  await expect(count).toHaveText("Showing 1 of 10 labs");
  await expect(page.locator("#lab-00")).toBeVisible();

  await page.getByLabel("Status").selectOption("all");
  await page.getByLabel("Search the labs").fill("zzzz-no-such-lab");
  await expect(page.locator("#lab-empty")).toBeVisible();
  await expect(count).toHaveText("Showing 0 of 10 labs");
});

test("a search can be shared as a link", async ({ page }) => {
  await page.goto("learn.html?q=axiom");
  await expect(page.getByLabel("Search the labs")).toHaveValue("axiom");
  await expect(page.locator("#lab-04")).toBeVisible();
});

test("the glossary search finds a term", async ({ page }) => {
  await page.goto("concepts.html#glossary");
  await page.getByLabel("Search terms").fill("ghost");
  await expect(page.locator("#g-ghost")).toBeVisible();
  await expect(page.locator("#g-bazel")).toBeHidden();
  await expect(page.locator("#term-count")).toHaveText(/Showing \d+ of 22 terms/);
});

test("keyboard: skip link first, then visible focus in the navigation", async ({
  page,
  isMobile,
}) => {
  test.skip(isMobile, "keyboard flow is checked on desktop");
  await page.goto("index.html");
  await page.keyboard.press("Tab");
  const skip = page.getByRole("link", { name: "Skip to content" });
  await expect(skip).toBeFocused();
  await expect(skip).toBeInViewport();
  await page.keyboard.press("Enter");
  await expect(page).toHaveURL(/#main$/);

  await page.goto("index.html");
  await page.keyboard.press("Tab"); // skip link
  await page.keyboard.press("Tab"); // brand
  await page.keyboard.press("Tab"); // first nav link
  const focused = page.locator(":focus");
  await expect(focused).toHaveText("Home");
  const outline = await focused.evaluate((el) => getComputedStyle(el).outlineStyle);
  expect(outline).not.toBe("none");
});

test("keyboard: the mobile menu opens and closes with Escape", async ({ page, isMobile }) => {
  test.skip(!isMobile, "menu button only shows on small screens");
  await page.goto("index.html");
  const toggle = page.getByRole("button", { name: "Menu" });
  await toggle.focus();
  await page.keyboard.press("Enter");
  await expect(page.locator("#site-nav")).toBeVisible();
  await page.keyboard.press("Escape");
  await expect(page.locator("#site-nav")).toBeHidden();
  await expect(toggle).toBeFocused();
});

test("the site still works without JavaScript", async ({ browser }) => {
  const context = await browser.newContext({ javaScriptEnabled: false });
  const page = await context.newPage();
  await page.goto(new URL("learn.html", BASE).href);
  await expect(page.locator(".lab")).toHaveCount(10);
  await expect(page.getByRole("navigation", { name: "Main" })).toBeVisible();
  await context.close();
});

test("a mistyped deep link shows a styled 404 whose buttons lead to real pages", async ({
  page,
}) => {
  const res = await page.goto("labs/no-such-lab/deeper/page");
  expect(res?.status()).toBe(404);
  await expect(page.getByRole("heading", { level: 1 })).toHaveText(/not in the lab notebook/);
  // The stylesheet loaded: the header is laid out as on every other page.
  const sheets = await page.evaluate(() => document.styleSheets.length);
  expect(sheets).toBeGreaterThan(0);
  const brand = page.locator(".brand img");
  await expect(brand).toBeVisible();
  expect(
    await brand.evaluate((img) => /** @type {HTMLImageElement} */ (img).naturalWidth),
  ).toBeGreaterThan(0);

  await page.getByRole("link", { name: "Open the learning path" }).click();
  await expect(page).toHaveURL(/learn\.html$/);
  await expect(page.getByRole("heading", { level: 1 })).toHaveText(/Ten labs/);
});

test("the landing is short and offers exactly three ways in", async ({ page }) => {
  await page.goto("index.html");
  const doors = page.getByRole("navigation", { name: "Start here" }).getByRole("link");
  await expect(doors).toHaveCount(3);
  await expect(doors.nth(0)).toContainText("Episodes");
  await expect(doors.nth(1)).toContainText("Blog");
  await expect(doors.nth(2)).toContainText("Code");
  // The headline and the first way in show without scrolling, on desktop and phone.
  await expect(page.locator("h1")).toBeInViewport();
  await expect(doors.nth(0)).toBeInViewport();
  const words = await page
    .locator("main")
    .evaluate((m) => /** @type {HTMLElement} */ (m).innerText.split(/\s+/).filter(Boolean).length);
  expect(words, "landing words").toBeLessThan(350);
  await expect(page.getByRole("heading", { name: "Proven so far, and not yet" })).toBeVisible();
});

test("the Watch page says plainly that nothing is published", async ({ page }) => {
  await page.goto("watch.html");
  await expect(page.locator(".lede")).toContainText("No episode is published yet.");
  // No embedded players and no requests to video sites.
  await expect(page.locator("iframe, video")).toHaveCount(0);
});

test("every page offers the same three-item navigation, and internal notes stay out of it", async ({
  page,
}) => {
  for (const path of PAGES.filter((p) => !p.startsWith("devlog/"))) {
    await page.goto(path);
    const links = page.locator("#site-nav a"); // hidden behind Menu on phones
    await expect(links, path).toHaveText(["Home", "Episodes", "Blog"]);
    const footer = page.locator("footer");
    await expect(
      footer.getByRole("link", { name: /Devlog|Roadmap|Evidence|Decisions/ }),
      path,
    ).toHaveCount(0);
  }
});

test("the Episodes page lists five episodes with a plain status, none published", async ({
  page,
}) => {
  await page.goto("episodes.html");
  const items = page.locator("ol.runs > li");
  await expect(items).toHaveCount(5);
  for (let i = 0; i < 5; i++) await expect(items.nth(i).locator(".status")).toHaveCount(1);
  await expect(page.locator(".lede")).toContainText("None is published yet");
  await expect(page.locator("iframe, video, audio")).toHaveCount(0);
  await page.getByRole("link", { name: "Read the experiment's lab note" }).click();
  await expect(page).toHaveURL(/blog\/2026-12-21-one-rule-three-checks\.html$/);
});

test("internal pages are kept and still reachable from About", async ({ page }) => {
  await page.goto("about.html");
  for (const [name, url] of [
    ["Devlog", /devlog\/index\.html$/],
    ["Loop roadmap", /roadmap\.html$/],
    ["Evidence board", /evidence\.html$/],
    ["The first pilot plan", /watch\.html$/],
  ]) {
    await page.goto("about.html");
    await page.locator("main").getByRole("link", { name, exact: true }).click();
    await expect(page).toHaveURL(url);
  }
});
