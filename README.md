# Fourier analysis of Gaussian pulse trains

[![Build / numerical checks](https://github.com/Lukazzz-RZ/Gaussian-pulse-fourier-analysis/actions/workflows/tests.yml/badge.svg)](https://github.com/Lukazzz-RZ/Gaussian-pulse-fourier-analysis/actions/workflows/tests.yml)

**Numerical Fourier reconstruction and convergence analysis for narrow periodic pulses.**

This Python project studies how the number of harmonics needed for accurate reconstruction changes with the ratio of the period (P) to the Gaussian width (delta_t).

![Fourier reconstruction for different truncation orders](figures/Evolution%20with%20Terms.png)

## Mathematical model

The reference signal is a sum of Gaussian pulses of the form

$$g(t)=\exp\left[-\left(\frac{t-t_0}{\delta_t}\right)^2\right].$$

Fourier coefficients are computed by numerical quadrature over one period, then used to reconstruct the signal with a finite number of harmonics. For an ideal infinite periodic Gaussian train, the magnitude of the Fourier coefficients decays proportionally to

$$\exp\left[-\left(\frac{\pi n\delta_t}{P}\right)^2\right].$$

The exponential decay explains why narrow pulses require more harmonics. The numerical experiment uses a three-pulse reference signal and the ideal periodic train as its theoretical comparison.

## Numerical results

![Reconstruction error versus truncation order](figures/Error%20vs%20Fterm.png)

The script measures maximum absolute error, mean squared error and relative discrete L2 error. The parameter sweeps illustrate the approximately linear scaling of the required truncation order with the width ratio at fixed error tolerance.

![Error curves for different pulse widths](figures/Errror%20vs%20Ratios.png)

[Comparison of Gaussian pulse trains](figures/GaussTrains.png)

## Run the experiment

```bash
python -m pip install -r requirements.txt
python fourier_gaussian_pulse.py --ratio 50 --max-terms 30 --output results
```

The default configuration evaluates (P=3), (P/\delta_t=50), harmonic counts 5–30 in steps of five, and a maximum-error tolerance of 0.005. The command saves English-labelled approximation and error figures together with `errors.csv`. Omit `--output` to display the figures interactively. Use `--ratio` and `--max-terms` for alternative truncation studies; advanced settings are in [SimulationConfig](fourier_gaussian_pulse.py). The multi-ratio figures summarize the original parameter sweep; the command reproduces an individual ratio.

[Source code](fourier_gaussian_pulse.py)

## Verification

Run `python -m unittest discover -s tests -v`. The numerical tests check known analytical cases and are configured to run in [GitHub Actions](.github/workflows/tests.yml). The workflow also verifies figure and CSV export.

## Citation

See [CITATION.cff](CITATION.cff) for software citation metadata.
