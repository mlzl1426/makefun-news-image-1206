// Sunday 6 December 2026 world-news image entry (Node 22, standard library only).
// The picture beside this file is the entry: 34 dated, sourced stories from
// 6 continents, 13 drawn scenes, a world map and a date-check calendar,
// drawn by draw.py and copied byte-for-byte to the output directory so two
// runs always produce identical bytes.
import { copyFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(new URL("./entry.png", import.meta.url), join(outDir, "entry.png"));
console.log("entry.png copied: Sunday 6 December 2026, 34 stories, 13 scenes");
