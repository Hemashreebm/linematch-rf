# LineMatch

Transmission-Line and RF Matching Analyzer. A lossless-line calculator uses complex reflection coefficients to derive VSWR, return loss, mismatch loss, input impedance and power transfer with a mismatched source.

![Generated Transmission lines and RF result](examples/frequency-sweep.png)

[Architecture](docs/ARCHITECTURE.md) · [Curriculum](docs/SYLLABUS_MAPPING.md) · [Evidence](docs/TEST_EVIDENCE.md) · [Status](STATUS.md)

## Setup and verification

Python 3.10 or newer and Matplotlib. The calculator and unit tests use the standard library. Matplotlib generates the report plot.

Install the plotting dependencies with `python -m pip install -r requirements.txt`.

### Run

Requires Python and Matplotlib. Open `examples/report.html` locally alongside the CSV and plot for the interactive sweep. The 1 m, 50 Ω line uses a velocity factor of 0.66 and a 75 Ω source.

```powershell
py scripts/verify.py
```

Use `python3 scripts/verify.py` on other platforms.

## Results and scope

- Ten Python tests passed for matched, open and short terminations, quarter-wave transforms, passive power bounds and invalid inputs. The report sweeps 1–300 MHz over five loads.

Analytical model with a constant velocity factor and a lossless single-mode line. The output contains synthetic calculations and no physical measurements.

## Limitations and next checks

This is an ideal, lossless line with a constant velocity factor. Physical cable loss, calibration and VNA measurements are outside scope.

## Attribution and license

See [attribution](docs/ORIGINALITY.md) for the implementation history and team context. The repository does not declare a project-wide open-source license.
