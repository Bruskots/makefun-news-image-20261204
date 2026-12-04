// news-image-20261204 — make.fun entry.
// The repository holds the finished front page as entry.png (rendered by
// render.py in this same repository). This program copies it, byte for
// byte, to the grader's output directory, so both runs write identical
// bytes. It uses only the Node standard library and needs no network.
import { copyFileSync, existsSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const source = join(here, "entry.png");
if (!existsSync(source)) {
  throw new Error("entry.png is missing from the repository");
}
mkdirSync(outDir, { recursive: true });
copyFileSync(source, join(outDir, "entry.png"));
