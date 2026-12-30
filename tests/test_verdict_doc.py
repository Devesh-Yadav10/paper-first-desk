"""Keep the synthetic worked verdict and its documented output in sync."""

import json
from pathlib import Path
import shlex
import subprocess
import sys
import unittest


class VerdictDocumentationTest(unittest.TestCase):
    def test_worked_example_matches_judge(self):
        root = Path(__file__).resolve().parents[1]
        document = (root / "docs" / "reading-a-verdict.md").read_text(encoding="utf-8")
        command = document.split("```bash\n", 1)[1].split("\n```", 1)[0]
        expected = json.loads(document.split("```json\n", 1)[1].split("\n```", 1)[0])
        argv = shlex.split(command)
        self.assertEqual(argv[0], "python3")
        result = subprocess.run([sys.executable, *argv[1:]], cwd=root,
                                capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertEqual(json.loads(result.stdout), expected)
        self.assertEqual(expected["verdict"], "REJECTED")


if __name__ == "__main__":
    unittest.main()
