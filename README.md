# LineMatch

Transmission-Line and RF Matching Analyzer. A lossless-line calculator uses complex reflection coefficients to derive VSWR, return loss, mismatch loss, input impedance and power transfer with a mismatched source.

![Generated Transmission lines and RF result](examples/frequency-sweep.png)

[Architecture](docs/ARCHITECTURE.md) · [Curriculum](docs/SYLLABUS_MAPPING.md) · [Evidence](docs/TEST_EVIDENCE.md) · [Status](STATUS.md)

## Reproduce

Requires Python and Matplotlib. Open `examples/report.html` locally alongside the CSV and plot for the interactive sweep. The 1 m, 50 Ω line uses a velocity factor of 0.66 and a 75 Ω source.

```powershell
py scripts/verify.py
```

Use `python3 scripts/verify.py` on other platforms.

## Results and scope

- Nine Python tests passed for matched, open and short terminations, quarter-wave transforms, passive power bounds and invalid inputs. The report sweeps 1–300 MHz over five loads.

Analytical model with a constant velocity factor and a lossless single-mode line. The output contains synthetic calculations and no physical measurements.
