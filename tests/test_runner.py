"""Exercise the runner using synthetic inputs, without puzzle data."""

from contextlib import redirect_stdout, redirect_stderr
import io
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import run


class RunnerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "Day 1").mkdir()
        self.root_patch = patch.object(run, "ROOT", self.root)
        self.root_patch.start()
        self.addCleanup(self.root_patch.stop)
        self.out = io.StringIO()
        self.err = io.StringIO()

    def invoke(self, *args):
        with redirect_stdout(self.out), redirect_stderr(self.err):
            return run.main(list(args))

    def solution(self, code):
        (self.root / "Day 1" / "solution.py").write_text(code, encoding="utf-8")

    def test_runs_both_parts_and_preserves_input(self):
        (self.root / "Day 1" / "input.txt").write_bytes(b" 7\r\n\r\n")
        self.solution("def part1(data): return repr(data)\ndef part2(data): return 42\n")
        self.assertEqual(self.invoke("1"), 0)
        self.assertIn(repr(" 7\r\n\r\n"), self.out.getvalue())
        self.assertIn("part 2: 42", self.out.getvalue())

    def test_custom_input_and_single_part(self):
        data = self.root / "custom.txt"
        data.write_text("abc", encoding="utf-8")
        self.solution("def part1(data): raise AssertionError('must not run')\ndef part2(data): return len(data)\n")
        self.assertEqual(self.invoke("1", "--part", "2", "--input", str(data)), 0)
        self.assertIn("part 2: 3", self.out.getvalue())

    def test_missing_input_explains_next_step(self):
        self.assertEqual(self.invoke("1"), 1)
        self.assertIn("--input PATH", self.err.getvalue())

    def test_unfinished_part_does_not_hide_finished_part(self):
        (self.root / "Day 1" / "input.txt").write_text("", encoding="utf-8")
        self.solution("def part1(data): return 0\ndef part2(data): raise NotImplementedError\n")
        self.assertEqual(self.invoke("1"), 2)
        self.assertIn("part 1: 0", self.out.getvalue())
        self.assertIn("part 2: not implemented yet", self.out.getvalue())

    def test_invalid_day_is_rejected(self):
        with self.assertRaises(SystemExit) as caught:
            self.invoke("0")
        self.assertEqual(caught.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
