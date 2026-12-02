import unittest
from exposure import analyze


class ExposureTests(unittest.TestCase):
    def test_sample(self):
        with open("examples/ramp.pgm") as stream:
            report = analyze(stream)
        self.assertEqual((report["black_pixels"], report["white_pixels"],
                          report["clipped_percent"], report["distinct_levels"]), (2, 1, 37.5, 7))

    def test_high_depth(self):
        report = analyze(["P2 2 1 65535 40000 40000"])
        self.assertEqual(report["minimum_observed"], 40000)
        self.assertEqual(report["clipped_percent"], 0)

    def test_count_and_range(self):
        for pixels in ["", "3 4", "-1", "16"]:
            with self.subTest(pixels=pixels), self.assertRaises(ValueError):
                analyze(["P2 1 1 15 " + pixels])

    def test_headers(self):
        for header in ["P5", "P2 0 1 15", "P2 1 1 65536", "P2 2"]:
            with self.subTest(header=header), self.assertRaises(ValueError):
                analyze([header])
