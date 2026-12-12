"""Regression coverage for confidence endpoints and a midpoint prediction.

Run from the project root with
    python calibration.py examples/endpoints.csv --bins 2
"""

import json
from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
ARGS = [
    'calibration.py',
    'examples/endpoints.csv',
    '--bins',
    '2',
]


class CommandLineTest(unittest.TestCase):
    def run_cli(self, args):
        return subprocess.run(
            [sys.executable, "-X", "utf8", *args],
            cwd=ROOT, capture_output=True, encoding="utf-8", timeout=10,
        )

    def test_endpoints_report(self):
        result = self.run_cli(ARGS)
        self.assertEqual(result.returncode, 0, result.stderr)
        expected = (
            {'observations': 3,
             'bins': 2,
             'brier': 0.4166666666666667,
             'expected_calibration_error': 0.16666666666666666,
             'reliability': [{'bin': 0,
                              'count': 1,
                              'mean_probability': 0.0,
                              'event_rate': 0.0},
                             {'bin': 1,
                              'count': 2,
                              'mean_probability': 0.75,
                              'event_rate': 0.5}]}
        )
        self.assertEqual(json.loads(result.stdout), expected)

    def test_missing_input_reports_error_without_partial_output(self):
        args = ARGS.copy()
        args[1] = "examples/missing-input.csv"
        result = self.run_cli(args)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertTrue(result.stderr.strip())
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
