import unittest
import numpy as np
from fourier_gaussian_pulse import (
    gaussian, compute_fourier_coefficients, reconstruct_fourier_series,
    max_absolute_error, mean_squared_error, relative_l2_error,
)

class FourierTests(unittest.TestCase):
    def test_known_harmonics(self):
        period = 3.0
        def signal(t):
            return 2 + 0.7*np.cos(2*np.pi*t/period) - 0.3*np.sin(4*np.pi*t/period)
        coeff = compute_fourier_coefficients(signal, period, 4)
        expected = np.zeros((5, 2))
        expected[0, 0] = 4
        expected[1, 0] = 0.7
        expected[2, 1] = -0.3
        np.testing.assert_allclose(coeff, expected, atol=1e-10)
        t = np.linspace(0, period, 301)
        np.testing.assert_allclose(reconstruct_fourier_series(t, coeff, period), signal(t), atol=1e-10)

    def test_gaussian_convergence(self):
        t = np.linspace(0, 1, 1000, endpoint=False)
        signal = lambda t: gaussian(t, 0.5, 0.07)
        low = reconstruct_fourier_series(t, compute_fourier_coefficients(signal, 1, 3), 1)
        high = reconstruct_fourier_series(t, compute_fourier_coefficients(signal, 1, 20), 1)
        self.assertLess(relative_l2_error(signal(t), high), relative_l2_error(signal(t), low))
        self.assertLess(max_absolute_error(signal(t), high), 1e-6)

    def test_error_metrics(self):
        a = np.array([1.0, 2.0])
        b = np.array([0.0, 2.0])
        self.assertEqual(max_absolute_error(a,b), 1)
        self.assertEqual(mean_squared_error(a,b), 0.5)
        self.assertAlmostEqual(relative_l2_error(a,b), 1/np.sqrt(5))

if __name__ == "__main__":
    unittest.main()
