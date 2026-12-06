"""Generate a numerical sweep, plot and self-contained interactive evidence report."""
import csv
import json
from pathlib import Path
from math import isfinite

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from src.linematch import analyze


def main():
    output = Path("examples")
    output.mkdir(exist_ok=True)
    loads = {"Matched 50 Ω": 50, "Resistive 100 Ω": 100, "Reactive 35+j30 Ω": 35+30j,
             "Open circuit": None, "Short circuit": 0}
    table = {}
    figures, axes = plt.subplots(2, 1, figsize=(8, 6), sharex=True)
    # Open and short are represented analytically in the table. Their |Γ| curves coincide.
    with (output / "frequency-sweep.csv").open("w", encoding="utf8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["load", "frequency_MHz", "gamma_load_mag", "gamma_input_real",
                         "gamma_input_imag", "input_R_ohm", "input_X_ohm", "VSWR",
                         "return_loss_dB", "mismatch_loss_dB", "source_transfer_fraction"])
        frequencies = list(range(1, 301))
        for label, load in loads.items():
            table[label] = []
            for f in frequencies:
                r = analyze(load, frequency_hz=f*1e6, length_m=1, source_ohm=75)
                z = r.input_ohm
                writer.writerow([label, f, abs(r.gamma_load), r.gamma_input.real, r.gamma_input.imag,
                                 z.real if z is not None else "open",
                                 z.imag if z is not None else "", r.vswr, r.return_loss_db,
                                 r.mismatch_loss_db, r.source_transfer])
                pretty = lambda x: f"{x:.4g}" if isfinite(x) else "∞"
                table[label].append([f, pretty(abs(r.gamma_load)), pretty(r.vswr),
                                     pretty(r.return_loss_db), pretty(r.mismatch_loss_db),
                                     f"{z.real:.3g} {z.imag:+.3g}j Ω" if z is not None else "Open",
                                     f"{100*r.source_transfer:.3g}%"])
            style = "--" if load == 0 else "-"
            axes[0].plot(frequencies, [float(row[1]) for row in table[label]], style, label=label)
            axes[1].plot(frequencies, [float(row[-1][:-1]) for row in table[label]], style)
    axes[0].set(ylabel="Reflection magnitude", ylim=(-.04,1.04))
    axes[1].set(xlabel="Frequency (MHz)", ylabel="Source power delivered (%)", ylim=(-4,104))
    axes[0].legend(ncol=2, fontsize=8)
    figures.suptitle("Lossless 50 Ω line · 1 m · velocity factor 0.66 · 75 Ω source")
    figures.tight_layout()
    figures.savefig(output / "frequency-sweep.png", dpi=150)
    template = Path("examples/report.template.html").read_text(encoding="utf8")
    (output / "report.html").write_text(template.replace("/* SWEEP_DATA */{}", json.dumps(table)),
                                        encoding="utf8")
    assert sum(len(rows) for rows in table.values()) == 1500
    print("PASS exported 1500 numerical sweep points, plot and interactive report")


if __name__ == "__main__":
    main()
