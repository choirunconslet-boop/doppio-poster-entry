// Doppio poster entry for make.fun (Node 22, standard library only).
//
// The entry is the X post itself: this repository's poster.png is posted on X
// from a public account with the caption the bounty rules require, and
// POST.json names that post. This program's only job is to hand POST.json to
// the grader: it reads POST.json from the repository root, checks it parses
// as JSON and carries a `url` string, then writes the exact same bytes to
// /output/POST.json, where the gate reads it.
//
// The POST.json shipped here holds a placeholder address, so the gate
// refuses it as it stands. Replace it with the real post's address
// (https://x.com/<handle>/status/<id>) before submitting.
//
// Local run:
//   mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts
// out/POST.json is then byte for byte this directory's POST.json.

import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const BOT_DIR = process.env.MAKEFUN_BOT_DIR ?? "/bot";
const OUTPUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

const sourcePath = join(BOT_DIR, "POST.json");

let raw: Buffer;
try {
  raw = readFileSync(sourcePath);
} catch (err) {
  console.error(`POST.json could not be read from ${BOT_DIR}: ${(err as Error).message}`);
  process.exit(1);
}

let parsed: unknown;
try {
  parsed = JSON.parse(raw.toString("utf8"));
} catch (err) {
  console.error(`POST.json is not valid JSON: ${(err as Error).message}`);
  process.exit(1);
}

if (
  typeof parsed !== "object" ||
  parsed === null ||
  typeof (parsed as { url?: unknown }).url !== "string" ||
  ((parsed as { url: string }).url.length === 0)
) {
  console.error("POST.json must be an object with a non-empty string `url`.");
  process.exit(1);
}

mkdirSync(OUTPUT_DIR, { recursive: true });
try {
  writeFileSync(join(OUTPUT_DIR, "POST.json"), raw);
} catch (err) {
  console.error(`POST.json could not be written to ${OUTPUT_DIR}: ${(err as Error).message}`);
  process.exit(1);
}

console.log(`POST.json copied to ${join(OUTPUT_DIR, "POST.json")}`);
