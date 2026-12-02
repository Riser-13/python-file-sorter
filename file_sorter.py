import argparse
import shutil
from pathlib import Path

EXTENSION_MAP = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".csv", ".xlsx", ".pptx"},
    "Audio_Video": {".mp3", ".wav", ".mp4", ".mov", ".mkv"},
    "Archives": {".zip", ".tar", ".gz", ".rar", ".7z"},
    "Code": {".py", ".js", ".ts", ".html", ".css", ".json", ".md"},
}


def get_category(suffix: str) -> str:
    ext = suffix.lower()
    for category, extensions in EXTENSION_MAP.items():
        if ext in extensions:
            return category
    return "Other"


def get_unique_path(dest_path: Path) -> Path:
    """Avoid overwriting files if the same filename already exists."""
    if not dest_path.exists():
        return dest_path

    counter = 1
    while True:
        new_name = f"{dest_path.stem}_{counter}{dest_path.suffix}"
        candidate = dest_path.with_name(new_name)
        if not candidate.exists():
            return candidate
        counter += 1


def organize_folder(
    target_dir: Path, output_dir: Path | None = None, dry_run: bool = False
) -> None:
    if not target_dir.is_dir():
        raise NotADirectoryError(f"Not a valid directory: {target_dir}")

    base_output = output_dir if output_dir else target_dir
    moved_count = 0

    for item in target_dir.iterdir():
        if not item.is_file():
            continue

        category = get_category(item.suffix)
        dest_folder = base_output / category
        dest_path = get_unique_path(dest_folder / item.name)

        if dry_run:
            print(f"[DRY RUN] {item.name} -> {category}/{dest_path.name}")
        else:
            dest_folder.mkdir(parents=True, exist_ok=True)
            shutil.move(str(item), str(dest_path))
            print(f"Moved: {item.name} -> {category}/{dest_path.name}")

        moved_count += 1

    if moved_count == 0:
        print("No files found to organize.")
    else:
        action = "Would organize" if dry_run else "Organized"
        print(f"\nDone! {action} {moved_count} file(s).")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Organize files into category folders by extension."
    )
    parser.add_argument("folder", type=Path, help="Path to the folder to organize")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=None,
        help="Optional destination folder for sorted subdirectories",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview changes without moving any files",
    )
    args = parser.parse_args()
    organize_folder(args.folder, output_dir=args.output, dry_run=args.dry_run)


if __name__ == "__main__":
    main()

