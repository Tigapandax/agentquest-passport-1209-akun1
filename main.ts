// AgentQuest Passport Pictures entry: writes the passport picture to
// /output/entry.png after validating it against the gate rules
// (whole PNG, 1024x1024, at most 1 MiB).
import { readFileSync, writeFileSync, renameSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const MAX_BYTES = 1024 * 1024;
const botDir = process.env.MAKEFUN_BOT_DIR ?? ".";
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

const png = readFileSync(join(botDir, "entry.png"));

function fail(msg: string): never {
  console.error(`entry.png invalid: ${msg}`);
  process.exit(1);
}

if (png.length === 0 || png.length > MAX_BYTES) {
  fail(`size ${png.length} outside 1..${MAX_BYTES}`);
}
const signature = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
for (let i = 0; i < signature.length; i++) {
  if (png[i] !== signature[i]) fail("missing PNG signature");
}
if (png.toString("ascii", 12, 16) !== "IHDR") fail("missing IHDR chunk");
// A whole PNG ends with the IEND chunk; reject a truncated file.
if (png.toString("ascii", png.length - 8, png.length - 4) !== "IEND") {
  fail("missing IEND chunk (truncated PNG)");
}
const width = png.readUInt32BE(16);
const height = png.readUInt32BE(20);
if (width !== 1024 || height !== 1024) {
  fail(`dimensions ${width}x${height}, expected 1024x1024`);
}

mkdirSync(outDir, { recursive: true });
const tmpPath = join(outDir, "entry.png.tmp");
writeFileSync(tmpPath, png);
renameSync(tmpPath, join(outDir, "entry.png"));
console.log(`entry.png written: ${width}x${height}, ${png.length} bytes`);
