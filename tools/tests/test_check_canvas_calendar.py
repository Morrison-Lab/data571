"""Self-test for check_canvas_calendar.py: the real files agree, and a moved date is caught.

Run: python3 tools/tests/test_check_canvas_calendar.py
"""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CHECK = ROOT / "tools/check_canvas_calendar.py"
EVENTS = ROOT / "tools/canvas-calendar-events.json"


def run(events):
    return subprocess.run([sys.executable, str(CHECK), str(events)], capture_output=True, text=True)


class CheckCanvasCalendarTest(unittest.TestCase):
    def test_real_files_agree(self):
        result = run(EVENTS)
        # The count guards the parser: update it when a midterm, review or
        # no-class day is added to or removed from both files.
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("11 dated entries agree", result.stdout)

    def test_moved_midterm_is_caught(self):
        text = EVENTS.read_text()
        moved = text.replace("\"date\": \"2026-11-13\"", "\"date\": \"2026-11-12\"")
        self.assertNotEqual(moved, text)
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "events.json"
            path.write_text(moved)
            result = run(path)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Nov 12", result.stderr)

    def test_dropped_no_class_day_is_caught(self):
        text = EVENTS.read_text()
        dropped = text.replace("\"date\": \"2026-11-11\"", "\"date\": \"2026-11-10\"")
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "events.json"
            path.write_text(dropped)
            self.assertNotEqual(run(path).returncode, 0)


if __name__ == "__main__":
    unittest.main()
