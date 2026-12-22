import assert from "node:assert/strict";
import { chromium } from "playwright";

const base = process.env.TEST_URL || "http://127.0.0.1:4173/v2-preview.html";
const browser = await chromium.launch({ headless: true });
const failures = [];
try {
  for (const width of [320, 375, 414, 1440]) {
    const page = await browser.newPage({ viewport: { width, height: 900 }, isMobile: width < 500, hasTouch: width < 500 });
    page.on("pageerror", error => failures.push(width + "px page error: " + error.message));
    page.on("requestfailed", request => failures.push(width + "px request failed: " + request.url() + " " + request.failure()?.errorText));
    page.on("response", response => { if (response.url().includes("/data/") && !response.ok()) failures.push(width + "px data response: " + response.status() + " " + response.url()); });
    const response = await page.goto(base, { waitUntil: "networkidle" });
    assert.equal(response?.ok(), true, width + "px page response");
    await page.waitForFunction(() => ["loaded", "error"].includes(document.documentElement.dataset.feedStatus), { timeout: 10000 });
    const feedState = await page.locator("#data-status").innerText();
    assert.equal(await page.locator("#data-status").getAttribute("data-state"), "loaded", width + "px feed load: " + feedState);
    assert.equal(await page.locator("#measure-d").innerText(), "666", width + "px D");
    assert.equal(await page.locator("#measure-a").innerText(), "Not computed", width + "px A");
    assert.equal(await page.locator("#measure-p").innerText(), "≥616", width + "px P");
    assert.match(await page.locator("#measure-p-note").innerText(), /2026-12-21.*partial/i);
    assert.equal(await page.locator("#incident-list .incident").count(), 291, width + "px incidents");
    assert.equal(await page.locator("#incident-list .source-link").count(), 866, width + "px metadata links");
    assert.match(await page.locator("#lineage-limits").innerText(), /metadata-only/i);
    assert.match(await page.locator("#incident-list .source-link").first().getAttribute("href"), /^https:\/\//);
    const dimensions = await page.evaluate(() => ({ width: document.documentElement.clientWidth, scroll: document.documentElement.scrollWidth }));
    assert.ok(dimensions.scroll <= dimensions.width, width + "px horizontal overflow");
    await page.locator("#incident-list details").first().locator("summary").click();
    assert.equal(await page.locator("#incident-list details[open]").count(), 1, width + "px source disclosure");
    await page.close();
  }
  assert.deepEqual(failures, []);
} finally { await browser.close(); }
console.log("Ladder v2 preview browser checks PASS: 320, 375, 414 and 1440px.");
