#!/usr/bin/env node
/**
 * Pre-renders Mermaid v11 diagrams to 3x high-DPI PNGs (via headless Chrome + playwright-core)
 * and LaTeX equations to pure-path self-contained SVGs (via mathjax-full).
 *
 * Usage:
 *   node scripts/book_renderer/render_assets.mjs --jobs <jobs.json>
 *
 * jobs.json schema:
 * {
 *   "mermaid": [{ "id": "...", "hash": "...", "code": "...", "accent": "#...", "accentSoft": "#...", "outPng": "..." }],
 *   "math":    [{ "hash": "...", "tex": "...", "display": true, "outSvg": "..." }],
 *   "metricsOut": "/path/to/math_metrics.json"
 * }
 */

import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";

const require = createRequire(import.meta.url);
const __dirname = path.dirname(fileURLToPath(import.meta.url));

function parseArgs(argv) {
  const args = {};
  for (let i = 2; i < argv.length; i++) {
    if (argv[i] === "--jobs" && argv[i + 1]) {
      args.jobs = argv[++i];
    }
  }
  return args;
}

function findChrome() {
  const candidates = [
    process.env.CHROME_PATH,
    process.env.PUPPETEER_EXECUTABLE_PATH,
    "/usr/bin/google-chrome",
    "/usr/bin/google-chrome-stable",
    "/usr/bin/chromium",
    "/usr/bin/chromium-browser",
    "/snap/bin/chromium",
  ].filter(Boolean);
  for (const c of candidates) {
    if (fs.existsSync(c)) return c;
  }
  return null;
}

function parseEx(val) {
  if (!val) return 0;
  const m = String(val).match(/(-?\d+(?:\.\d+)?)\s*ex/i);
  return m ? parseFloat(m[1]) : 0;
}

function renderMathJobs(mathJobs, metricsOut) {
  let existing = {};
  if (metricsOut && fs.existsSync(metricsOut)) {
    try {
      existing = JSON.parse(fs.readFileSync(metricsOut, "utf8"));
    } catch {
      existing = {};
    }
  }
  const metrics = { ...existing };
  const pending = mathJobs.filter(
    (j) => !fs.existsSync(j.outSvg) || !metrics[j.hash]
  );

  if (pending.length === 0) {
    console.log(`MathJax: all ${mathJobs.length} equations cached.`);
    return 0;
  }

  console.log(`MathJax: rendering ${pending.length} / ${mathJobs.length} equations...`);
  const { mathjax } = require("mathjax-full/js/mathjax.js");
  const { TeX } = require("mathjax-full/js/input/tex.js");
  const { SVG } = require("mathjax-full/js/output/svg.js");
  const { liteAdaptor } = require("mathjax-full/js/adaptors/liteAdaptor.js");
  const { RegisterHTMLHandler } = require("mathjax-full/js/handlers/html.js");
  const { AllPackages } = require("mathjax-full/js/input/tex/AllPackages.js");

  const adaptor = liteAdaptor();
  RegisterHTMLHandler(adaptor);

  const tex = new TeX({ packages: AllPackages });
  const svgOut = new SVG({ fontCache: "none" });
  const doc = mathjax.document("", { InputJax: tex, OutputJax: svgOut });

  let errors = 0;
  for (const job of pending) {
    try {
      fs.mkdirSync(path.dirname(job.outSvg), { recursive: true });
      const node = doc.convert(job.tex, { display: Boolean(job.display) });
      const containerHtml = adaptor.innerHTML(node);
      const svgMatch = containerHtml.match(/<svg[\s\S]*<\/svg>/i);
      if (!svgMatch) {
        throw new Error("MathJax did not emit an <svg> element");
      }
      let svgStr = svgMatch[0];
      const wMatch = svgStr.match(/\bwidth="([^"]+)"/i);
      const hMatch = svgStr.match(/\bheight="([^"]+)"/i);
      const styleMatch = svgStr.match(/\bstyle="([^"]+)"/i);
      const widthEx = parseEx(wMatch?.[1]);
      const heightEx = parseEx(hMatch?.[1]);
      let vAlignEx = 0;
      if (styleMatch) {
        const vaMatch = styleMatch[1].match(/vertical-align:\s*([^;]+)/i);
        vAlignEx = parseEx(vaMatch?.[1]);
      }

      // Typst's SVG renderer does not reliably inherit CSS currentColor; bake ink color explicitly.
      svgStr = svgStr.replace(/currentColor/g, "#111827");
      // Check for MathJax merror text
      if (containerHtml.includes("data-mjx-error")) {
        throw new Error(`MathJax TeX error in: ${job.tex.slice(0, 120)}`);
      }
      // Ensure xmlns attribute exists for standalone XML/SVG parsers (Typst & EPUB).
      if (!/\bxmlns="/.test(svgStr)) {
        svgStr = svgStr.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ');
      }
      // Remove CSS style vertical-align inside standalone SVG and keep clean XML
      svgStr = svgStr.replace(/\s+focusable="false"/g, "");
      fs.writeFileSync(job.outSvg, svgStr + "\n", "utf8");
      metrics[job.hash] = {
        widthEx: widthEx || 1,
        heightEx: heightEx || 1.5,
        vAlignEx,
        display: Boolean(job.display),
      };
    } catch (err) {
      errors++;
      console.error(`ERROR MathJax [${job.hash}]: ${err.message}\n  TeX: ${job.tex}`);
    }
  }

  if (metricsOut) {
    fs.mkdirSync(path.dirname(metricsOut), { recursive: true });
    fs.writeFileSync(metricsOut, JSON.stringify(metrics, null, 2) + "\n", "utf8");
  }
  console.log(`MathJax: done (${errors} error(s)).`);
  return errors;
}

async function renderMermaidJobs(mermaidJobs) {
  const pending = mermaidJobs.filter((j) => !fs.existsSync(j.outPng));
  if (pending.length === 0) {
    console.log(`Mermaid: all ${mermaidJobs.length} diagrams cached.`);
    return 0;
  }

  console.log(`Mermaid: rendering ${pending.length} / ${mermaidJobs.length} diagrams...`);
  const chromePath = findChrome();
  const mermaidScript = path.join(
    __dirname,
    "node_modules",
    "mermaid",
    "dist",
    "mermaid.min.js"
  );
  if (!fs.existsSync(mermaidScript)) {
    throw new Error(`Missing local Mermaid bundle at ${mermaidScript}. Run npm ci.`);
  }

  const { chromium } = require("playwright-core");
  const launchOpts = {
    headless: true,
    args: [
      "--no-sandbox",
      "--disable-setuid-sandbox",
      "--disable-dev-shm-usage",
      "--disable-gpu",
      "--font-render-hinting=none",
    ],
  };
  if (chromePath) {
    launchOpts.executablePath = chromePath;
    console.log(`Mermaid: using browser ${chromePath}`);
  } else {
    console.log("Mermaid: using Playwright default Chromium");
  }

  const browser = await chromium.launch(launchOpts);
  let errors = 0;

  try {
    const context = await browser.newContext({
      viewport: { width: 1200, height: 1400 },
      deviceScaleFactor: 3,
    });
    const page = await context.newPage();
    page.setDefaultTimeout(25000);

    await page.setContent(
      `<!doctype html>
<html>
<head>
<meta charset="utf-8">
<style>
  * { box-sizing: border-box; }
  html, body {
    margin: 0;
    padding: 0;
    background: #ffffff;
    color: #111827;
    font-family: "Liberation Sans", "DejaVu Sans", Arial, sans-serif;
  }
  #stage {
    display: inline-block;
    background: #ffffff;
    padding: 16px 20px;
    max-width: 1120px;
  }
  #stage svg {
    display: block;
    max-width: 1080px;
    height: auto !important;
  }
</style>
</head>
<body><div id="stage"></div></body>
</html>`,
      { waitUntil: "domcontentloaded" }
    );
    await page.addScriptTag({ path: mermaidScript });

    for (let i = 0; i < pending.length; i++) {
      const job = pending[i];
      fs.mkdirSync(path.dirname(job.outPng), { recursive: true });
      try {
        const res = await page.evaluate(
          async ({ id, code, accent, accentSoft }) => {
            const stage = document.getElementById("stage");
            stage.innerHTML = "";
            const isXY = code.trimStart().startsWith("xychart-beta");
            const themeVars = {
              fontFamily: '"Liberation Sans", "DejaVu Sans", Arial, sans-serif',
              fontSize: "13px",
              primaryColor: accentSoft || "#eef4f8",
              primaryBorderColor: accent || "#0369a1",
              primaryTextColor: "#111827",
              secondaryColor: "#f3f4f6",
              secondaryBorderColor: "#64748b",
              secondaryTextColor: "#111827",
              tertiaryColor: "#f8fafc",
              tertiaryBorderColor: "#94a3b8",
              tertiaryTextColor: "#111827",
              lineColor: "#334155",
              textColor: "#111827",
              edgeLabelBackground: "#ffffff",
              clusterBkg: "#f8fafc",
              clusterBorder: "#94a3b8",
              noteBkgColor: "#fef9e7",
              noteBorderColor: "#b45309",
              noteTextColor: "#111827",
              actorBkg: accentSoft || "#eef4f8",
              actorBorder: accent || "#0369a1",
              actorTextColor: "#111827",
              signalColor: "#1e293b",
              signalTextColor: "#111827",
              xyChart: {
                backgroundColor: "#ffffff",
                titleColor: "#111827",
                xAxisLabelColor: "#1f2937",
                xAxisTitleColor: "#111827",
                xAxisTickColor: "#475569",
                xAxisLineColor: "#475569",
                yAxisLabelColor: "#1f2937",
                yAxisTitleColor: "#111827",
                yAxisTickColor: "#475569",
                yAxisLineColor: "#475569",
                plotColorPalette: `${accent || "#0369a1"},#d97706,#0f766e,#b91c1c,#475569`,
              },
            };
            mermaid.initialize({
              startOnLoad: false,
              securityLevel: "loose",
              theme: "base",
              themeVariables: themeVars,
              flowchart: { curve: "basis", padding: 14, htmlLabels: true, useMaxWidth: true },
              sequence: { useMaxWidth: true, diagramMarginX: 20, diagramMarginY: 16, messageMargin: 32 },
              state: { useMaxWidth: true },
              xyChart: { width: isXY ? 820 : undefined, height: isXY ? 420 : undefined, showDataLabel: true },
            });
            const renderId = `mmd_${id.replace(/[^a-zA-Z0-9_]/g, "_")}_${Date.now()}`;
            const { svg } = await mermaid.render(renderId, code);
            stage.innerHTML = svg;
            const svgEl = stage.querySelector("svg");
            if (!svgEl) {
              return { ok: false, error: "No <svg> generated" };
            }
            const txt = stage.textContent || "";
            if (/Syntax error in text/i.test(txt) || /mermaid version/i.test(txt)) {
              return { ok: false, error: "Mermaid syntax error rendered: " + txt.slice(0, 120) };
            }
            // Allow layout to settle and check bbox
            await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)));
            const rect = stage.getBoundingClientRect();
            // Ensure wide SVG stays crisp within max-width
            return { ok: true, width: rect.width, height: rect.height };
          },
          { id: job.id, code: job.code, accent: job.accent, accentSoft: job.accentSoft }
        );

        if (!res.ok) {
          errors++;
          console.error(`ERROR Mermaid [${job.id}]: ${res.error}`);
          continue;
        }
        if (res.width < 20 || res.height < 20) {
          errors++;
          console.error(`ERROR Mermaid [${job.id}]: degenerate dimensions ${res.width}x${res.height}`);
          continue;
        }
        // Handle tall diagrams exceeding viewport height by adjusting viewport dynamically if needed
        const vp = page.viewportSize();
        if (Math.ceil(res.height) + 40 > vp.height) {
          await page.setViewportSize({ width: vp.width, height: Math.min(4000, Math.ceil(res.height) + 60) });
        }
        const stageLoc = page.locator("#stage");
        await stageLoc.screenshot({ path: job.outPng, type: "png", animations: "disabled" });
        if ((i + 1) % 25 === 0 || i + 1 === pending.length) {
          console.log(`Mermaid: ${i + 1}/${pending.length} rendered`);
        }
      } catch (err) {
        errors++;
        console.error(`ERROR Mermaid [${job.id}]: ${err.message}`);
      }
    }
  } finally {
    await browser.close();
  }

  console.log(`Mermaid: done (${errors} error(s)).`);
  return errors;
}

async function main() {
  const args = parseArgs(process.argv);
  if (!args.jobs || !fs.existsSync(args.jobs)) {
    console.error("Usage: node render_assets.mjs --jobs <jobs.json>");
    process.exit(1);
  }
  const spec = JSON.parse(fs.readFileSync(args.jobs, "utf8"));
  const mathErrs = renderMathJobs(spec.math || [], spec.metricsOut || null);
  const mmdErrs = await renderMermaidJobs(spec.mermaid || []);
  if (mathErrs > 0 || mmdErrs > 0) {
    console.error(`FAILED: ${mathErrs} MathJax error(s), ${mmdErrs} Mermaid error(s).`);
    process.exit(1);
  }
}

main().catch((err) => {
  console.error("FATAL:", err);
  process.exit(1);
});
