import io
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from additional_module import count_error_lines
import main

# since i used AI for this, i'll just explain the process
# create a know logs file with known counts, check the counts agains function
# simulate a console interaction by writing the logs file to a dir and reading the output to check it against a known output
class TestLogAnalyzer(unittest.TestCase):
    def setUp(self) -> None:
        self.sample_lines = [
            "2024-02-01 09:15:23 - INFO - Candidate 123 started test",
            "2024-02-01 09:17:10 - ERROR - Question service timeout",
            "2024-02-01 09:17:20 - ERROR - Question service timeout",
            "2024-02-02 11:05:45 - ERROR - Proctoring video upload failed",
            "2024-02-02 11:07:00 - WARNING - Slow network detected",
            "2024-02-02 12:00:00 - ERROR - Results API failed",
            "2024-02-03 08:00:00 - INFO - Daily maintenance",
            "malformed line without expected format",
            "2024-02-03 09:00:00 - ERROR - Login service unavailable",
            "2024-02-03 10:00:00 - ERROR - Another backend failure",
            "2024-02-03 10:05:00 - WARNING - ERROR keyword appears in message only",
        ]

    def _write_log_file(self, path: Path) -> None:
        path.write_text("\n".join(self.sample_lines) + "\n", encoding="utf-8")

    def test_count_error_lines_returns_daily_counts(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            log_path = Path(tmpdir) / "logs.txt"
            self._write_log_file(log_path)

            total_errors, by_day_dict = count_error_lines(str(log_path))

        self.assertEqual(total_errors, 6)
        self.assertEqual(by_day_dict, {
            "2024-02-01": 2,
            "2024-02-02": 2,
            "2024-02-03": 2,
        })

    def test_main_prints_total_and_daily_report_in_order(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            cwd = os.getcwd()
            try:
                os.chdir(tmpdir)
                log_path = Path(tmpdir) / "logs.txt"
                self._write_log_file(log_path)

                with patch("sys.stdout", new_callable=io.StringIO) as fake_stdout:
                    main.main()

                output = fake_stdout.getvalue().strip().splitlines()
            finally:
                os.chdir(cwd)

        expected = [
            "Total ERROR lines: 6",
            "2024-02-01: 2",
            "2024-02-02: 2",
            "2024-02-03: 2",
        ]

        self.assertEqual(output, expected)


if __name__ == "__main__":
    unittest.main()
