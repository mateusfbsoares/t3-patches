// Run with the path to the installed upstream apps/web as the only argument.
// No server, desktop session, credentials, or provider connection is needed.
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { mkdtempSync, mkdirSync, readFileSync, rmSync, statSync, writeFileSync } from "node:fs";
import { createRequire } from "node:module";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const { chromium } = createRequire(resolve(process.argv[2], "package.json"))("playwright");
const release = fileURLToPath(new URL("../bin/frontend-release", import.meta.url));
const state = mkdtempSync(join(tmpdir(), "frontend-reload-"));
const live = join(state, "frontend");
mkdirSync(live);
const browser = await chromium.launch({ headless: true });
try {
  const page = await browser.newPage();
  await page.route("**/*", route => {
    const url = new URL(route.request().url());
    if (url.origin !== "https://fixture.test") return route.abort();
    const file = url.pathname === "/" ? "index.html" : url.pathname.slice(1);
    return route.fulfill({ body: readFileSync(join(live, file)),
      contentType: file.endsWith(".js") ? "text/javascript" : "text/html" });
  });
  function activate(name) {
    const args = [state, "v1"];
    if (name) {
      const dir = join(state, name);
      mkdirSync(join(dir, "assets"), { recursive: true });
      writeFileSync(join(dir, "index.html"),
        `<title>${name}</title><script>window.lazy = () => import('/assets/${name}.js').then(m => m.default)</script>`);
      writeFileSync(join(dir, "assets", name + ".js"), `export default "${name}"`);
      args.push(dir, "revision", name);
    }
    execFileSync(release, args);
    const index = statSync(join(live, "index.html"));
    return [Math.floor(index.mtimeMs), index.size];
  }
  const first = activate("A");
  await page.goto("https://fixture.test/");
  const second = activate("B");
  assert.notDeepEqual(first, second);
  assert.equal(await page.evaluate(() => window.lazy()), "A");
  await page.reload();
  assert.equal(await page.title(), "B");
  assert.notDeepEqual(second, activate());
  assert.equal(await page.evaluate(() => window.lazy()), "B");
  await page.reload();
  assert.equal(await page.title(), "A");
  assert.equal(await page.evaluate(() => window.lazy()), "A");
} finally {
  await browser.close();
  rmSync(state, { recursive: true, force: true });
}
