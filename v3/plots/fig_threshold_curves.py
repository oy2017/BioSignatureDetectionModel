"""Threshold curves (REVISION2_PLAN.md, E3). (a) Share of labels left unresolved (1 - q <= p_true <= q) against the posterior
threshold q, one panel per gas and one line per population, prior and model (solid: noise-free spectrum; dashed: the
classifier's noisy realisation, same colour as its noise-free set), with q = 0.95 marked. (b) Distribution of p_true on the
955 POP-I planets (POP-III prior, noise-free), truly present and truly absent labels separately, as the share of that gas's
labels per bin of 0.05 on a logarithmic axis; the triangles mark what an uninformative spectrum gives under this prior
(0.29 for a present label, 0.71 for an absent one). (c) The same for the 200 Mission Candidate Sample planets.
Reads results/threshold_curves.csv (checks/threshold_curves.py) and results/identifiability_calibration{,_mcs}.csv.
Writes jhss/figures/fig_threshold_curves.png and the same file under results/figures/."""
import os, sys
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from style import INK, INK2, MUTED, GRID, SERIES, WIDTH, panel_label, save, plt  # noqa: E402
V3 = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); RES = os.path.join(V3, "results")
MOLS = ["CH4", "H2O", "CO2", "NH3"]; LAB = {"CH4": "CH$_4$", "H2O": "H$_2$O", "CO2": "CO$_2$", "NH3": "NH$_3$"}
# set key in threshold_curves.csv, legend label, colour, line style
LINES = [("pop1_nf", "POP-I, POP-III Prior (955)", SERIES[0], "-"), ("pop1_noisy", "POP-I, POP-III Prior, Noisy (200)", SERIES[0], (0, (3, 1.5))),
         ("pop1_popprior", "POP-I, Own Prior (200)", SERIES[1], "-"), ("pop1_noisy_popprior", "POP-I, Own Prior, Noisy (200)", SERIES[1], (0, (3, 1.5))),
         ("mcs", "Mission Candidate Sample (200)", SERIES[2], "-"), ("pop1_freeradius", "POP-I, Free Radius (200)", SERIES[3], "-"),
         ("haze_freehaze", "Hazed POP-I, Free-Haze Model (954)", SERIES[4], "-")]
C_PRES, C_ABS = SERIES[6], MUTED; EDGES = np.linspace(0, 1, 21)


def main():
    T = pd.read_csv(os.path.join(RES, "threshold_curves.csv")); T = T[(T.kind == "labels") & (T.labels == "all")]
    H = {"POP-I, POP-III Prior (955)": pd.read_csv(os.path.join(RES, "identifiability_calibration.csv")), "Mission Candidate Sample (200)": pd.read_csv(os.path.join(RES, "identifiability_calibration_mcs.csv"))}
    fig, axs = plt.subplots(3, 4, figsize=(WIDTH, WIDTH * 0.92), constrained_layout=True, sharey="row", gridspec_kw={"height_ratios": [1.25, 1, 1]})
    for j, m in enumerate(MOLS):
        a = axs[0, j]
        for key, lab, col, ls in LINES:
            x = T[(T.set == key) & (T.gas == m)].sort_values("q"); a.plot(x.q, 100 * x.unresolved, color=col, ls=ls, lw=1.15, label=lab)
        a.axvline(0.95, color=INK2, lw=0.7, ls=(0, (1, 1.5))); a.set_xlim(0.5, 1.0); a.set_ylim(0, 100); a.set_xticks([0.5, 0.6, 0.7, 0.8, 0.9, 1.0]); a.set_xticklabels(["0.5", "", "0.7", "", "0.9", ""])
        a.set_xlabel("Threshold $q$", fontsize=7.5); a.text(0.06, 0.93, LAB[m], transform=a.transAxes, fontsize=8.5, fontweight="bold", va="top")
        if j == 0: a.set_ylabel("Labels Unresolved (%)", fontsize=7.5); a.annotate("$q$ = 0.95", (0.95, 62), (0.925, 62), fontsize=6.3, color=INK2, ha="right", va="center")
        for i, (name, C) in enumerate(H.items()):
            h = axs[1 + i, j]; p = C[f"{m}_p_true"].to_numpy(float); y = C[f"{m}_true"].to_numpy(float) > -4
            for s, col, lab in ((~y, C_ABS, "Truly Absent Labels"), (y, C_PRES, "Truly Present Labels")):
                h.stairs(100 * np.histogram(p[s], EDGES)[0] / len(p), EDGES, color=col, lw=1.3, label=lab)
            for v in (0.05, 0.95): h.axvline(v, color=INK2, lw=0.7, ls=(0, (1, 1.5)))
            if i == 0: h.plot([0.29], [70], marker="v", ms=3.8, color=C_PRES, ls="none", clip_on=False); h.plot([0.71], [70], marker="v", ms=3.8, color=C_ABS, ls="none", clip_on=False)
            h.set_yscale("log"); h.set_ylim(0.08, 100); h.set_xlim(0, 1); h.set_xticks([0, 0.25, 0.5, 0.75, 1]); h.set_xticklabels(["0", "", "0.5", "", "1"]); h.set_yticks([0.1, 1, 10, 100]); h.set_yticklabels(["0.1", "1", "10", "100"]); h.grid(axis="x", visible=False)
            if i == 1: h.set_xlabel("$p_{\\rm true}$", fontsize=7.5)
            if j == 0: h.set_ylabel("Labels per Bin (%)", fontsize=7.5); h.text(0.03, 1.05, name, transform=h.transAxes, fontsize=7.2, va="bottom", color=INK, in_layout=False)
    for i, letter in enumerate("abc"): panel_label(axs[i, 0], letter)
    hl = axs[0, 0].get_legend_handles_labels(); fig.legend(*hl, loc="outside upper center", ncol=2, fontsize=6.6, handlelength=2.2, columnspacing=2.0, labelspacing=0.35)
    hl = axs[1, 0].get_legend_handles_labels(); fig.legend(*hl, loc="outside lower center", ncol=2, fontsize=6.6, handlelength=1.6, columnspacing=1.6)
    out = os.path.join(V3, "jhss", "figures", "fig_threshold_curves.png"); fig.savefig(out, bbox_inches="tight", pad_inches=0.03); print("wrote", out); save(fig, "fig_threshold_curves.png")


if __name__ == "__main__":
    main()
