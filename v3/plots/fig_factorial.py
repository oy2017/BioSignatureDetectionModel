"""The 2^4 factorial (REVISION2_PLAN.md, E1). (a) Main effects and the two-factor interactions with the population on the mean over gases
of the per-gas balanced credit, for the four held-out cases (colour: grid; filled: JWST precision, open: Tier-1 noise), with 95 % crossed
bootstrap intervals. (b) The sixteen cells by their mean over the four cases, with the frozen designs as reference lines. (c) The same effects
for each gas. Reads results/factorial/factorial_effects.csv (checks/factorial_effects.py). Writes jhss/figures/fig_factorial.png."""
import os, sys
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from style import INK, INK2, MUTED, GRID, SERIES, WIDTH, panel_label, save, plt  # noqa: E402
V3 = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); RES = os.path.join(V3, "results", "factorial")
MOLS = ["CH4", "H2O", "CO2", "NH3"]; LAB = {"CH4": "CH$_4$", "H2O": "H$_2$O", "CO2": "CO$_2$", "NH3": "NH$_3$"}
EFF = [("P", "Population (P)"), ("I", "Input Matching (I)"), ("T", "Thresholds (T)"), ("A", "Architecture (A)"), ("PxI", "P × I"), ("PxT", "P × T"), ("PxA", "P × A")]
CASES = [("local", "JWST", SERIES[0], True, "Local Condensation, JWST Precision"), ("local", "Tier-1", SERIES[0], False, "Local Condensation, Tier-1 Noise"),
         ("crossfield", "JWST", SERIES[1], True, "Photochemical, JWST Precision"), ("crossfield", "Tier-1", SERIES[1], False, "Photochemical, Tier-1 Noise")]
REFS = [("published", "Re-Implemented Classifier"), ("haze+deck-retrained", "Haze+Deck-Retrained"), ("B+bal-vote", "Vote, Broad Population"), ("C+B-mlp", "Matched Ensemble, Frozen")]


def effects(a, E, col, lo, hi, short=False):
    for k, (key, lab) in enumerate(EFF):
        for c, (g, p, colr, filled, _) in enumerate(CASES):
            r = E[(E.grid == g) & (E.precision == p) & (E.name == key)].iloc[0]; y = k + (c - 1.5) * 0.17
            a.plot([r[lo], r[hi]], [y, y], color=colr, lw=0.9, solid_capstyle="butt"); a.plot([r[col]], [y], marker="o", ms=3.4, mfc=colr if filled else "white", mec=colr, mew=0.9, ls="none")
    a.axvline(0, color=INK2, lw=0.7); a.set_ylim(len(EFF) - 0.5, -0.5); a.set_yticks(range(len(EFF))); a.set_yticklabels([e[1] if not short else e[0].replace("x", " × ") for e in EFF], fontsize=7)
    a.grid(axis="y", visible=False); a.tick_params(axis="x", labelsize=6.8)


def main():
    D = pd.read_csv(os.path.join(RES, "factorial_effects.csv")); E = D[D.kind == "effect"]; C = D[(D.kind == "cell") & D.grid.isin(["local", "crossfield"])]
    fig = plt.figure(figsize=(WIDTH, WIDTH * 0.80), constrained_layout=True); gs = fig.add_gridspec(2, 4, height_ratios=[1.25, 1]); gb = gs[1, :].subgridspec(1, 4)
    a = fig.add_subplot(gs[0, :2]); effects(a, E, "mean", "lo", "hi"); a.set_xlabel("Effect on Mean Balanced Credit", fontsize=7.5); a.set_xlim(-0.035, 0.11); panel_label(a, "a")
    b = fig.add_subplot(gs[0, 2:]); M = C.groupby("name")["mean"].mean(); cells = [n for n in M.index if n.startswith("P") and "@" not in n and len(n) == 8]; o = sorted(cells, key=lambda n: -M[n])
    for k, n in enumerate(o):
        full = n == "P+I+T+A+"; b.plot([M[n]], [k], marker="o", ms=4.0, color=SERIES[2] if n[1] == "+" else MUTED, mec=INK if full else "none", mew=0.9, ls="none")
    b.set_yticks(range(len(o))); b.set_yticklabels([" ".join(n[i:i + 2].replace("-", "−") for i in range(0, 8, 2)) for n in o], fontsize=6.2, family="monospace"); b.set_ylim(len(o) - 0.5, -0.5)
    for (key, lab), ls in zip(REFS, ((0, (1, 1.5)), (0, (3, 1.5)), (0, (5, 1.5, 1, 1.5)), "-")):
        b.axvline(M[key], color=INK2, lw=0.8, ls=ls, label=lab)
    b.set_xlabel("Mean Balanced Credit, Four Cases", fontsize=7.5); b.set_xlim(0.535, 0.69); b.grid(axis="y", visible=False); b.tick_params(axis="x", labelsize=6.8); b.legend(fontsize=5.6, loc="lower right", bbox_to_anchor=(1.0, 0.0), handlelength=2.4, frameon=True, framealpha=1.0, edgecolor="none", borderpad=0.3, labelspacing=0.3); panel_label(b, "b")
    for j, m in enumerate(MOLS):
        g = fig.add_subplot(gb[0, j]); effects(g, E, m, m + "_lo", m + "_hi", short=True); g.set_xlim(-0.11, 0.21); g.set_xticks([-0.1, 0, 0.1, 0.2]); g.text(0.96, 0.05, LAB[m], transform=g.transAxes, fontsize=8.5, fontweight="bold", va="bottom", ha="right")
        g.set_xlabel("Effect", fontsize=7.5)
        if j: g.set_yticklabels([])
        else: panel_label(g, "c")
    H = [plt.Line2D([], [], marker="o", ms=3.6, mfc=c if f else "white", mec=c, color=c, lw=0.9, label=lab) for _, _, c, f, lab in CASES]
    fig.legend(handles=H, loc="outside upper center", ncol=2, fontsize=6.6, handlelength=2.0, columnspacing=2.0, labelspacing=0.35)
    out = os.path.join(V3, "jhss", "figures", "fig_factorial.png"); fig.savefig(out, bbox_inches="tight", pad_inches=0.03); print("wrote", out); save(fig, "fig_factorial.png")


if __name__ == "__main__":
    main()
