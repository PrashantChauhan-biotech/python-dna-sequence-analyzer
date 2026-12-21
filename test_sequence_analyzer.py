import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).with_name("sequence_analyzer.py")


class AnalyzerTests(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            capture_output=True,
            text=True,
        )

    def test_pasted_sequence(self):
        result = self.run_cli("acgt gg")
        self.assertEqual(result.returncode, 0)
        self.assertIn("GC content: 66.7%", result.stdout)

    def test_sample_fasta_matches_pasted_sequence(self):
        result = self.run_cli("--fasta", str(SCRIPT.with_name("sample.fasta")))
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, self.run_cli("ACGTGG").stdout)

    def test_invalid_base_is_rejected(self):
        result = self.run_cli("ACNX")
        self.assertEqual(result.returncode, 2)
        self.assertIn("Use only A, C, G and T.", result.stderr)

    def test_multiple_fasta_records_are_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "two.fasta"
            path.write_text(">first\nACG\n>second\nTGG\n", encoding="utf-8")
            result = self.run_cli("--fasta", str(path))
        self.assertEqual(result.returncode, 2)
        self.assertIn("one sequence", result.stderr)


if __name__ == "__main__":
    unittest.main()
