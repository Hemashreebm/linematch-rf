import unittest
from math import inf

from src.linematch import C, analyze


class LineMatchTests(unittest.TestCase):
    def test_matched(self):
        r = analyze(50, frequency_hz=100e6, length_m=5)
        self.assertEqual((r.gamma_load, r.input_ohm, r.vswr, r.return_loss_db,
                          r.mismatch_loss_db, r.source_transfer), (0, 50, 1, inf, 0, 1))

    def test_open_and_short(self):
        opened, shorted = analyze(None), analyze(0)
        self.assertEqual((opened.gamma_load, opened.input_ohm), (1, None))
        self.assertEqual((shorted.gamma_load, shorted.input_ohm), (-1, 0))
        for result in opened, shorted:
            self.assertEqual((result.vswr, result.return_loss_db,
                              result.mismatch_loss_db, result.source_transfer), (inf, 0, inf, 0))

    def test_quarter_wave(self):
        f = 100e6
        length = C * 0.66 / (4 * f)
        self.assertAlmostEqual(analyze(100, frequency_hz=f, length_m=length).input_ohm.real, 25)
        self.assertAlmostEqual(abs(analyze(None, frequency_hz=f, length_m=length).input_ohm), 0)
        self.assertIsNone(analyze(0, frequency_hz=f, length_m=length).input_ohm)

    def test_half_wave_repeats_load(self):
        for load in (50, 100, 50+23j, None, 0):
            r = analyze(load, frequency_hz=50e6, length_m=C * 0.66 / 100e6)
            if load is None:
                self.assertIsNone(r.input_ohm)
            else:
                self.assertAlmostEqual(abs(r.input_ohm-load), 0)

    def test_magnitude_invariant(self):
        for f in (1e6, 25e6, 500e6):
            r = analyze(30+40j, frequency_hz=f, length_m=2)
            self.assertAlmostEqual(abs(r.gamma_load), abs(r.gamma_input))

    def test_source_conjugate_match(self):
        self.assertAlmostEqual(analyze(75-25j, source_ohm=75+25j).source_transfer, 1)
        self.assertAlmostEqual(analyze(100, source_ohm=50).source_transfer, 8/9)

    def test_normalization_and_losses(self):
        r = analyze(100)
        self.assertEqual(r.normalized_load, 2)
        self.assertAlmostEqual(r.vswr, 2)
        self.assertAlmostEqual(r.return_loss_db, 9.54242509439)
        self.assertAlmostEqual(r.mismatch_loss_db, 0.51152522447)

    def test_passive_power_bounds(self):
        for load in (0, 1+120j, 500, None):
            for f in (0, 1e6, 25e6, 500e6):
                r = analyze(load, frequency_hz=f, length_m=2, source_ohm=45-100j)
                self.assertTrue(0 <= r.source_transfer <= 1)
                self.assertGreaterEqual(r.mismatch_loss_db, 0)

    def test_weakly_dissipative_load(self):
        result = analyze(1e-16 + 30j)
        expected = 4 * 50 * 1e-16 / (50**2 + 30**2)
        self.assertAlmostEqual(result.source_transfer / expected, 1)
        self.assertLess(result.vswr, inf)
        self.assertGreater(result.return_loss_db, 0)
        reactive = analyze(30j)
        self.assertEqual((reactive.source_transfer, reactive.mismatch_loss_db), (0, inf))

    def test_invalid_inputs(self):
        for kwargs in ({"z0_ohm": 0}, {"velocity_factor": 2}, {"length_m": -1},
                       {"frequency_hz": -4}, {"frequency_hz": inf}, {"source_ohm": -1}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                analyze(50, **kwargs)
        for load in (-20, complex("nan"), complex(inf)):
            with self.subTest(load=load), self.assertRaises(ValueError):
                analyze(load)


if __name__ == "__main__":
    unittest.main()
