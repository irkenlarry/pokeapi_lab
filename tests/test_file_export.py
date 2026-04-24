from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from src.utils.file_export import export_api_field_report


class FileExportTests(TestCase):
    def test_export_api_field_report_creates_log_file(self) -> None:
        report = {
            "endpoint": "pokemon/pikachu",
            "total_fields": 4,
            "simple_fields": ["name (str)", "height (int)"],
            "list_fields": ["abilities (list)"],
            "dict_fields": ["sprites (dict)"],
            "other_fields": [],
        }

        with TemporaryDirectory() as temp_dir:
            exported_file = export_api_field_report(report, output_dir=Path(temp_dir))

            self.assertTrue(exported_file.exists())
            self.assertEqual(exported_file.suffix, ".log")
            content = exported_file.read_text(encoding="utf-8")
            self.assertIn("Endpoint: pokemon/pikachu", content)
            self.assertIn("Simple fields (2):", content)
            self.assertIn("- abilities (list)", content)
