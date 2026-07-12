import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "parse_semgrep_baseline.py"
FIXTURES = ROOT / "tests" / "fixtures" / "semgrep"


class ParseSemgrepBaselineTests(unittest.TestCase):
    def run_parser(self, fixture: str, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(SCRIPT), str(FIXTURES / fixture), *args],
            text=True,
            capture_output=True,
            check=False,
        )

    def test_json_output_deduplicates(self) -> None:
        result = self.run_parser("sample.json", "--format", "json")
        self.assertEqual(result.returncode, 0)
        payload = json.loads(result.stdout)
        self.assertEqual(len(payload["findings"]), 2)
        self.assertEqual(payload["findings"][0]["finding_id"], "SG-001")

    def test_exclude_third_party(self) -> None:
        result = self.run_parser("sample.json", "--format", "json", "--exclude-third-party")
        self.assertEqual(result.returncode, 0)
        payload = json.loads(result.stdout)
        self.assertEqual(len(payload["findings"]), 1)
        self.assertEqual(payload["findings"][0]["path"], "src/app.py")

    def test_empty_results(self) -> None:
        result = self.run_parser("empty.json", "--format", "json")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(json.loads(result.stdout), {"findings": []})

    def test_invalid_json(self) -> None:
        result = self.run_parser("invalid.json")
        self.assertEqual(result.returncode, 1)
        self.assertIn("Invalid JSON", result.stderr)

    def test_output_file(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "findings.json"
            result = self.run_parser("sample.json", "--format", "json", "--output", str(output))
            self.assertEqual(result.returncode, 0)
            self.assertEqual(len(json.loads(output.read_text())["findings"]), 2)


if __name__ == "__main__":
    unittest.main()
