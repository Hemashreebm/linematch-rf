# Architecture

```mermaid
flowchart LR
    A["Line, source and termination"] --> B["Reflection and impedance transforms"] --> C["Sweep metrics and report"]
```

Requires Python and Matplotlib. Open `examples/report.html` locally alongside the CSV and plot for the interactive sweep. The 1 m, 50 Ω line uses a velocity factor of 0.66 and a 75 Ω source.

## Equations

- `ΓL = (ZL − Z0) / (ZL + Z0)`. Multiply by the phase factor for a round trip of length `2l`.
- `Zin = Z0(1 + Γin)/(1 − Γin)`. Open impedance is represented by `None`.
- `VSWR = (1 + |Γ|)/(1 − |Γ|)`, return loss is `−20 log10 |Γ|` and mismatch loss is `−10 log10(1 − |Γ|²)`.
- Source-to-load available power ratio is `(1 − |Γs|²)(1 − |Γin|²)/|1 − Γs Γin|²`.

[Pozar textbook reference](SYLLABUS_MAPPING.md)
