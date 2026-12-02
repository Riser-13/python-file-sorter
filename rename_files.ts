import * as fs from "node:fs";
import * as path from "node:path";

interface RenameOptions {
  folder: string;
  prefix: string;
  dryRun: boolean;
}

function parseArgs(argv: string[]): RenameOptions {
  const folder = argv[2];
  if (!folder) {
    throw new Error("Usage: ts-node rename_files.ts <folder> [--prefix <text>] [--dry-run]");
  }

  let prefix = "item_";
  let dryRun = false;

  for (let i = 3; i < argv.length; i++) {
    const arg = argv[i];
    if (arg === "--dry-run") {
      dryRun = true;
    } else if (arg === "--prefix" && argv[i + 1]) {
      prefix = argv[i + 1];
      i++;
    }
  }

  return { folder, prefix, dryRun };
}

function renameFiles({ folder, prefix, dryRun }: RenameOptions): void {
  const resolvedDir = path.resolve(folder);
  if (!fs.existsSync(resolvedDir) || !fs.statSync(resolvedDir).isDirectory()) {
    throw new Error(`Not a valid directory: ${resolvedDir}`);
  }

  const files = fs
    .readdirSync(resolvedDir, { withFileTypes: true })
    .filter((entry) => entry.isFile())
    .map((entry) => entry.name)
    .sort();

  if (files.length === 0) {
    console.log("No files found to rename.");
    return;
  }

  files.forEach((fileName, idx) => {
    const ext = path.extname(fileName);
    const padded = String(idx + 1).padStart(3, "0");
    const nextName = `${prefix}${padded}${ext}`;
    const oldPath = path.join(resolvedDir, fileName);
    const newPath = path.join(resolvedDir, nextName);

    if (dryRun) {
      console.log(`[DRY RUN] ${fileName} -> ${nextName}`);
    } else {
      fs.renameSync(oldPath, newPath);
      console.log(`Renamed: ${fileName} -> ${nextName}`);
    }
  });
}

try {
  const options = parseArgs(process.argv);
  renameFiles(options);
} catch (err) {
  const message = err instanceof Error ? err.message : String(err);
  console.error(`Error: ${message}`);
  process.exit(1);
}
