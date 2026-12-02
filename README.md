# Python File Sorter

A lightweight command-line tool written in Python that organizes cluttered folders into categorized subfolders based on file extensions. Built using only the Python standard library (`argparse`, `pathlib`, and `shutil`), it supports preview mode, custom output directories, and automatic duplicate filename handling.

## Features

- **Extension-based sorting:** Groups files into `Images`, `Documents`, `Audio_Video`, `Archives`, `Code`, or `Other` (case-insensitive matching).
- **Safe preview mode (`--dry-run`):** Prints planned file moves without modifying or moving any files.
- **Custom output folder (`-o` / `--output`):** Places sorted category folders into a separate destination directory instead of inside the target folder.
- **Duplicate protection:** Appends `_1`, `_2`, and so on when a file with the same name already exists in the destination folder.
- **Zero external dependencies:** Uses only Python's built-in standard library.

## Supported Categories

| Category | Extensions |
| :--- | :--- |
| `Images` | `.jpg`, `.jpeg`, `.png`, `.gif`, `.webp`, `.svg` |
| `Documents` | `.pdf`, `.doc`, `.docx`, `.txt`, `.csv`, `.xlsx`, `.pptx` |
| `Audio_Video` | `.mp3`, `.wav`, `.mp4`, `.mov`, `.mkv` |
| `Archives` | `.zip`, `.tar`, `.gz`, `.rar`, `.7z` |
| `Code` | `.py`, `.js`, `.ts`, `.html`, `.css`, `.json`, `.md` |
| `Other` | Any file extension not listed above |

## Usage

Preview changes without moving any files:

```bash
python file_sorter.py /path/to/target_folder --dry-run

# TypeScript Batch File Renamer

A lightweight command-line utility written in TypeScript that renames files in a target folder with a consistent prefix and zero-padded numbering (`001`, `002`, etc.), while preserving each file's extension.

## Features

- **Sequential numbering:** Renames files cleanly with zero-padded indices (`item_001.png`, `item_002.pdf`, ...).
- **Custom prefix (`--prefix`):** Choose your own filename prefix instead of the default `item_`.
- **Safe preview mode (`--dry-run`):** Preview planned renames in the terminal without modifying any files.
- **Typed CLI arguments:** Uses explicit TypeScript interfaces and directory validation before renaming.

## Usage

Preview changes without renaming files:

```bash
npx ts-node rename_files.ts /path/to/folder --prefix photo_ --dry-run

