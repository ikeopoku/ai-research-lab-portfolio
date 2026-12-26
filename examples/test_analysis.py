import tempfile
import unittest
from pathlib import Path
from analyze import fit, load_data


class AnalysisTests(unittest.TestCase):
    def test_exact_line(self):
        result = fit([(1, 3), (2, 5), (3, 7), (4, 9)])
        self.assertAlmostEqual(result["slope"], 2)
        self.assertAlmostEqual(result["intercept"], 1)
        self.assertAlmostEqual(result["r"], 1)
        self.assertAlmostEqual(result["r2"], 1)

    def test_constant_x(self):
        with self.assertRaises(ValueError):
            fit([(2, 1), (2, 2), (2, 3)])

    def test_invalid_data(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.csv"
            path.write_text(
                "district,internet_access_pct,livelihood_index\nA,101,30\n",
                encoding="utf-8",
            )
            with self.assertRaises(ValueError):
                load_data(path)

    def test_sample(self):
        path = Path(__file__).with_name("districts.csv")
        self.assertEqual(fit(load_data(path))["n"], 8)


if __name__ == "__main__":
    unittest.main()
