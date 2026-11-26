#!/usr/bin/env node
// Entry point for the 26 November 2026 news-image entry.
// The picture itself is drawn ahead of time by draw26.py and ships in this
// repository as entry.png. All this program does is hand that file to the
// grader: read it, check it is really the image we mean to submit, and
// write the identical bytes to /output/entry.png. No network, no clock,
// no randomness anywhere in this path.
import { createHash } from "node:crypto";
import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const SOURCE = join(HERE, "entry.png");
const OUTDIR = "/output";
const TARGET = join(OUTDIR, "entry.png");

function die(message) {
  console.error(`main.ts: ${message}`);
  process.exit(1);
}

function sha256(bytes) {
  return createHash("sha256").update(bytes).digest("hex");
}

function main() {
  if (!existsSync(SOURCE)) die("entry.png is missing from the repository");
  const bytes = readFileSync(SOURCE);

  // PNG signature: 89 50 4E 47 0D 0A 1A 0A.
  const magic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  for (let i = 0; i < magic.length; i++) {
    if (bytes[i] !== magic[i]) die("entry.png does not start with a PNG signature");
  }
  // IHDR width and height live at bytes 16..24, big-endian.
  const width = bytes.readUInt32BE(16);
  const height = bytes.readUInt32BE(20);
  if (width !== 1024 || height !== 1024) {
    die(`entry.png must be 1024x1024, got ${width}x${height}`);
  }
  if (bytes.length > 1024 * 1024) {
    die(`entry.png must be at most 1 MiB, got ${bytes.length} bytes`);
  }

  mkdirSync(OUTDIR, { recursive: true });
  writeFileSync(TARGET, bytes);
  const written = readFileSync(TARGET);
  if (sha256(written) !== sha256(bytes)) {
    die("the copy in /output does not match entry.png byte for byte");
  }
  console.log(
    `wrote ${TARGET} (${written.length} bytes, sha256 ${sha256(written)})`,
  );
}

main();
