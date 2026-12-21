import tempfile
import unittest
from pathlib import Path

from signal_lab import inspect_csv


class CsvReportTests(unittest.TestCase):
    def test_inspect_csv_reads_rows_and_preserves_quality_evidence(self):
        csv_text = (
            "project_id,status,owner\n"
            "P-1,Done,LJ\n"
            "P-2,,LJ\n"
            "P-2,,LJ\n"
        )

        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "projects.csv"
            path.write_text(csv_text, encoding="utf-8")

            report = inspect_csv(path)

        self.assertEqual(report["rows"], 3)
        self.assertEqual(report["columns"], ["owner", "project_id", "status"])
        self.assertEqual(report["missing_cells"], 2)
        self.assertEqual(report["duplicate_rows"], 1)
        self.assertEqual(report["status_counts"], {"Done": 1, "UNKNOWN": 2})
        self.assertEqual(report["quality_score"], 77.8)


if __name__ == "__main__":
    unittest.main()
