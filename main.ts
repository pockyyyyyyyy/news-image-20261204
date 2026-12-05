// Entry program for the make.fun bounty news-image-20261204.
//
// The page itself is drawn by draw_page.py (Python + PIL) into entry.png,
// which sits next to this file. This program only checks that the image is
// a well-formed 1024x1024 PNG under 1 MiB and copies it to the output
// directory the grader provides. Standard library only: no dependencies,
// no network access, no image decoding beyond the PNG header.

import { chmodSync, copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const SOURCE_NAME = "entry.png";
const EXPECTED_WIDTH = 1024;
const EXPECTED_HEIGHT = 1024;
const MAX_BYTES = 1024 * 1024;

// PNG file signature: 89 50 4E 47 0D 0A 1A 0A.
const SIGNATURE = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
// A zero-length IEND chunk is 4 length bytes (00 00 00 00) + "IEND" +
// 4 CRC bytes = 12 bytes total.
const IEND_TAIL = Buffer.from([
  0x00, 0x00, 0x00, 0x00, 0x49, 0x45, 0x4e, 0x44, 0xae, 0x42, 0x60, 0x82,
]);

function fail(message: string): never {
  console.error(`error: ${message}`);
  process.exit(1);
}

function main(): void {
  const here = new URL(".", import.meta.url).pathname;
  const sourcePath = join(here, SOURCE_NAME);

  if (!existsSync(sourcePath)) {
    fail(`could not find ${SOURCE_NAME} next to main.ts`);
  }

  const bytes = readFileSync(sourcePath);

  if (bytes.length < 8 || !bytes.subarray(0, 8).equals(SIGNATURE)) {
    fail(`${SOURCE_NAME} does not start with the PNG signature`);
  }

  // IHDR must be the first chunk: 4-byte length (13), then "IHDR".
  if (bytes.length < 33) {
    fail(`${SOURCE_NAME} is too short to hold a PNG header`);
  }
  const ihdrLength = bytes.readUInt32BE(8);
  const ihdrType = bytes.subarray(12, 16).toString("ascii");
  if (ihdrLength !== 13 || ihdrType !== "IHDR") {
    fail(`${SOURCE_NAME} has no valid IHDR chunk`);
  }

  const width = bytes.readUInt32BE(16);
  const height = bytes.readUInt32BE(20);
  if (width !== EXPECTED_WIDTH || height !== EXPECTED_HEIGHT) {
    fail(
      `${SOURCE_NAME} is ${width}x${height}, expected ` +
        `${EXPECTED_WIDTH}x${EXPECTED_HEIGHT}`,
    );
  }

  if (bytes.length > MAX_BYTES) {
    fail(`${SOURCE_NAME} is ${bytes.length} bytes, over the 1 MiB limit`);
  }

  if (bytes.length < 12 || !bytes.subarray(bytes.length - 12).equals(IEND_TAIL)) {
    fail(`${SOURCE_NAME} does not end with a zero-length IEND chunk`);
  }

  const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
  mkdirSync(outDir, { recursive: true });
  const targetPath = join(outDir, SOURCE_NAME);

  copyFileSync(sourcePath, targetPath);
  chmodSync(targetPath, 0o644);

  const copied = statSync(targetPath);
  if (copied.size !== bytes.length) {
    fail(
      `copied file is ${copied.size} bytes, expected ${bytes.length} bytes`,
    );
  }

  console.log(`copied ${bytes.length} bytes to ${targetPath}`);
}

main();
