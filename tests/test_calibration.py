import io
import unittest
from calibration import summarize


def report(rows, bins=2):
    return summarize(io.StringIO("probability,outcome\n" + rows), bins)


class CalibrationTests(unittest.TestCase):
    def test_example(self):
        result = report("0.25,0\n0.25,0\n0.75,1\n0.75,0")
        self.assertEqual(result["brier"], 0.1875)
        self.assertEqual(result["expected_calibration_error"], 0.25)

    def test_endpoints(self):
        result = report("0,0\n1,1")
        self.assertEqual(result["brier"], 0)
        self.assertEqual([r["bin"] for r in result["reliability"]], [0, 1])

    def test_decimal_boundary(self):
        rows = report("0.58,1\n0.5799999999999999999,0", 100)["reliability"]
        self.assertEqual([r["bin"] for r in rows], [57, 58])

    def test_weighting(self):
        self.assertEqual(report("0,0\n0,0\n1,0")["expected_calibration_error"], 1/3)

    def test_invalid(self):
        for rows in ("", "0,2", "NaN,1", "1.1,0", "-0.1,0", "0,1,2"):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                report(rows)
