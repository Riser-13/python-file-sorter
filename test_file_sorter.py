import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from file_sorter import get_category, get_unique_path, organize_folder


class TestFileSorter(unittest.TestCase):
    def test_get_category_case_insensitive_and_fallback(self) -> None:
        self.assertEqual(get_category(".JPG"), "Images")
        self.assertEqual(get_category(".pdf"), "Documents")
        self.assertEqual(get_category(".MP4"), "Audio_Video")
        self.assertEqual(get_category(".zip"), "Archives")
        self.assertEqual(get_category(".PY"), "Code")
        self.assertEqual(get_category(".unknown"), "Other")
        self.assertEqual(get_category(""), "Other")

    def test_organize_in_place_and_skip_subdirectories(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            (root / "photo.png").write_text("img", encoding="utf-8")
            (root / "notes.txt").write_text("doc", encoding="utf-8")
            (root / "mystery.xyz").write_text("misc", encoding="utf-8")
            nested_dir = root / "existing_folder"
            nested_dir.mkdir()
            (nested_dir / "inside.py").write_text("print(1)", encoding="utf-8")

            organize_folder(root)

            self.assertTrue((root / "Images" / "photo.png").is_file())
            self.assertTrue((root / "Documents" / "notes.txt").is_file())
            self.assertTrue((root / "Other" / "mystery.xyz").is_file())
            self.assertFalse((root / "photo.png").exists())
            self.assertTrue((nested_dir / "inside.py").is_file())

    def test_output_directory_flag_behavior(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            base = Path(tmp_dir)
            source = base / "source_files"
            dest = base / "sorted_output"
            source.mkdir()
            (source / "app.py").write_text("code", encoding="utf-8")

            organize_folder(source, output_dir=dest)

            self.assertTrue((dest / "Code" / "app.py").is_file())
            self.assertFalse((source / "app.py").exists())
            self.assertFalse((source / "Code").exists())

    def test_duplicate_filename_handling(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            code_dir = root / "Code"
            code_dir.mkdir()
            (code_dir / "script.py").write_text("existing", encoding="utf-8")
            (root / "script.py").write_text("incoming", encoding="utf-8")

            organize_folder(root)

            self.assertEqual((code_dir / "script.py").read_text(encoding="utf-8"), "existing")
            self.assertEqual((code_dir / "script_1.py").read_text(encoding="utf-8"), "incoming")
            self.assertFalse((root / "script.py").exists())

    def test_get_unique_path_increments_counter(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            folder = Path(tmp_dir)
            first = folder / "report.pdf"
            second = folder / "report_1.pdf"
            first.touch()
            second.touch()

            result = get_unique_path(first)
            self.assertEqual(result, folder / "report_2.pdf")

    def test_dry_run_does_not_move_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            sample = root / "archive.zip"
            sample.write_text("zipdata", encoding="utf-8")

            buffer = io.StringIO()
            with redirect_stdout(buffer):
                organize_folder(root, dry_run=True)

            output = buffer.getvalue()
            self.assertIn("[DRY RUN]", output)
            self.assertTrue(sample.is_file())
            self.assertFalse((root / "Archives").exists())

    def test_invalid_target_directory_raises(self) -> None:
        missing = Path("/nonexistent_dir_for_test_file_sorter")
        with self.assertRaises(NotADirectoryError):
            organize_folder(missing)


if __name__ == "__main__":
    unittest.main()
