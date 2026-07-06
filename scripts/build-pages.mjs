import { spawnSync } from "node:child_process";
import { cpSync, rmSync, writeFileSync } from "node:fs";
import { resolve } from "node:path";

const root = process.cwd();
const outDir = resolve(root, "out");
const docsDir = resolve(root, "docs");
const nextBin = resolve(root, "node_modules", "next", "dist", "bin", "next");

process.env.GITHUB_PAGES = "true";

const build = spawnSync(process.execPath, [nextBin, "build"], {
  cwd: root,
  env: process.env,
  stdio: "inherit"
});

if (build.status !== 0) {
  process.exit(build.status ?? 1);
}

rmSync(docsDir, { recursive: true, force: true });
cpSync(outDir, docsDir, { recursive: true });
writeFileSync(resolve(docsDir, ".nojekyll"), "");

console.log("GitHub Pages export written to docs/");
