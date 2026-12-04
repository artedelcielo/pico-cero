import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { createRequire } from "node:module";
import { pathToFileURL } from "node:url";

const require = createRequire(
  path.resolve(process.cwd(), "hyperframes-studio", "package.json")
);
const puppeteer = require("puppeteer-core");

function findChromeExecutable() {
  const candidates = [
    path.join(
      os.homedir(),
      ".cache",
      "puppeteer",
      "chrome",
      "win64-150.0.7871.24",
      "chrome-win64",
      "chrome.exe"
    ),
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe",
  ];
  for (const c of candidates) {
    if (fs.existsSync(c)) return c;
  }
  throw new Error("No Chromium/Chrome/Edge executable found.");
}

const [, , htmlPath, outPdfPath] = process.argv;
if (!htmlPath || !outPdfPath) {
  console.error("Usage: node render_editorial_pdf.mjs <input.html> <output.pdf>");
  process.exit(1);
}

const exe = findChromeExecutable();
const browser = await puppeteer.launch({
  executablePath: exe,
  headless: true,
  args: ["--no-sandbox", "--disable-setuid-sandbox", "--disable-gpu"],
});

try {
  const page = await browser.newPage();
  await page.setViewport({ width: 816, height: 1056, deviceScaleFactor: 2 });
  await page.goto(pathToFileURL(path.resolve(htmlPath)).href, {
    waitUntil: "networkidle0",
    timeout: 45000,
  });
  await page.evaluate(() => document.fonts.ready);
  await new Promise((r) => setTimeout(r, 350));

  fs.mkdirSync(path.dirname(path.resolve(outPdfPath)), { recursive: true });
  await page.pdf({
    path: path.resolve(outPdfPath),
    format: "Letter",
    printBackground: true,
    margin: { top: "0in", right: "0in", bottom: "0in", left: "0in" },
    preferCSSPageSize: true,
  });
  console.log("PDF rendered:", path.resolve(outPdfPath));
} finally {
  await browser.close();
}
