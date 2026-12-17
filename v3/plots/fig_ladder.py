"""The retrieval ladder (REVISION2_PLAN.md, E2). (a) WASP-39 b: posterior median and 16th to 84th percentiles of log H2O at each rung, with the
spectrum's JWST errors (filled) and with Ariel's Tier-1 sigma (open); the 1e-4 label threshold and the range of published retrievals that include
the bands below 2.5 micron. (b) Chi-squared per measured bin of the best-fitting sample at JWST errors, by rung, for the four planets.
(c) The posterior probability that the abundance exceeds 1e-4 for every label scored present, by rung and errors.
Reads results/ladder/ladder.csv (ladder_retrieval.py). Writes jhss/figures/fig_ladder.png. Runs that have not finished are left blank."""
import os, sys
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from style import INK, INK2, MUTED, GRID, SERIES, SEQ, WIDTH, panel_label, save, plt  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402
V3 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, V3); import ladder_rows  # noqa: E402
RUNGS = ["L0", "L1", "L2", "L2t", "L3", "L4", "L5", "L6"]
RLAB = ["L0\nBaseline", "L1\nRadius", "L2\nAbundance\nPrior", "L2t\nTemperature\nPrior", "L3\nAerosols", "L4\nAbsorbers", "L5\nL1 to L4", "L6\nL5 + L2t"]
NAME = {"WASP-39b": "WASP-39 b", "TOI-270d": "TOI-270 d", "K2-18b": "K2-18 b", "GJ1214b": "GJ 1214 b"}; GAS = {"CH4": "CH$_4$", "H2O": "H$_2$O", "CO2": "CO$_2$"}
ROWS = [("WASP-39b", "H2O"), ("TOI-270d", "CH4"), ("TOI-270d", "CO2"), ("K2-18b", "CH4"), ("GJ1214b", "CH4"), ("GJ1214b", "CO2")]      # the labels scored present (results/jwst_panel/label_sources.csv)
PUB = (-3.69, -1.13)      # published log H2O of WASP-39 b from retrievals whose data include the 0.6 to 2.5 micron bands (jhss/r2_literature_notes.md, 2.1)


def main():
    R = ladder_rows.load(); R = R[R["sim"] < 0]      # one row per case: the last attempt that did not stop at a cap
    def row(pl, prec, g):
        r = R[(R.planet == pl) & (R.precision == prec) & (R.rung == g)]; return None if r.empty else r.iloc[-1]
    fig = plt.figure(figsize=(WIDTH, WIDTH * 0.92), constrained_layout=True); gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.15], width_ratios=[1.25, 1])
    a = fig.add_subplot(gs[0, 0]); a.axhspan(*PUB, color=SEQ[0], lw=0, zorder=0); a.axhline(-4, color=INK2, lw=0.8, ls=(0, (4, 2)))
    for prec, dx, filled, lab in (("jwst", -0.13, True, "JWST Errors"), ("tier1", 0.13, False, "Tier-1 σ")):
        for k, g in enumerate(RUNGS):
            r = row("WASP-39b", prec, g)
            if r is None: continue
            a.plot([k + dx, k + dx], [r["H2O_lo"], r["H2O_hi"]], color=SERIES[0], lw=1.0, solid_capstyle="butt"); a.plot([k + dx], [r["H2O_med"]], marker="o", ms=4.2, mfc=SERIES[0] if filled else "white", mec=SERIES[0], mew=1.0, ls="none", label=lab if k == 0 else None)
    a.set_xticks(range(len(RUNGS))); a.set_xticklabels(RUNGS, fontsize=7); a.set_xlim(-0.5, len(RUNGS) - 0.5); a.set_ylim(-6.2, -0.8); a.set_ylabel("log$_{10}$ H$_2$O, WASP-39 b", fontsize=7.5); a.grid(axis="x", visible=False); a.tick_params(axis="y", labelsize=7)
    a.text(-0.42, PUB[1] - 0.12, "Published Range", fontsize=6.2, color=INK2, ha="left", va="top"); a.text(-0.42, -3.93, "Label Threshold", fontsize=6.2, color=INK2, ha="left", va="bottom")      # at the left, where the first three rungs lie a decade below
    a.legend(fontsize=6.4, loc="lower left", handletextpad=0.3, borderaxespad=0.2); panel_label(a, "a")
    b = fig.add_subplot(gs[0, 1])
    for j, pl in enumerate(NAME):
        y = [None if row(pl, "jwst", g) is None else row(pl, "jwst", g)["chi2_per_bin"] for g in RUNGS]; k = [i for i, v in enumerate(y) if v is not None]
        b.plot(k, [y[i] for i in k], marker="o", ms=3.6, lw=1.1, color=SERIES[j], label=NAME[pl])
    b.axhline(1, color=INK2, lw=0.7, ls=(0, (4, 2))); b.set_yscale("log"); b.set_xticks(range(len(RUNGS))); b.set_xticklabels(RUNGS, fontsize=7); b.set_xlim(-0.5, len(RUNGS) - 0.5); b.set_ylabel("χ² per Bin, JWST Errors", fontsize=7.5)
    b.grid(axis="x", visible=False); b.tick_params(axis="y", labelsize=7); b.set_ylim(0.7, 90); b.legend(fontsize=6.2, loc="upper right", ncol=2, handlelength=1.6, labelspacing=0.3, columnspacing=0.9, borderaxespad=0.2); panel_label(b, "b")      # the limits leave headroom above the largest value, so that the legend covers no point
    c = fig.add_subplot(gs[1, :]); cmap = LinearSegmentedColormap.from_list("seq", ["#ffffff"] + SEQ); labs = []; M = np.full((2 * len(ROWS), len(RUNGS)), np.nan)
    for i, (pl, m) in enumerate(ROWS):
        for j, (prec, pn) in enumerate((("jwst", "JWST Errors"), ("tier1", "Tier-1 σ"))):
            labs.append(f"{NAME[pl]}, {GAS[m]}, {pn}")
            for k, g in enumerate(RUNGS):
                r = row(pl, prec, g)
                if r is not None: M[2 * i + j, k] = r[f"{m}_p_present"]
    c.imshow(np.ma.masked_invalid(M), cmap=cmap, vmin=0, vmax=1, aspect="auto")
    for (i, k), v in np.ndenumerate(M):
        if not np.isnan(v): c.text(k, i, f"{v:.2f}", ha="center", va="center", fontsize=6.4, color="white" if v > 0.55 else INK)
    c.set_xticks(range(len(RUNGS))); c.set_xticklabels(RLAB, fontsize=6.4); c.set_yticks(range(len(labs))); c.set_yticklabels(labs, fontsize=6.6); c.grid(False); c.tick_params(length=0)
    for i in range(2, len(labs), 2): c.axhline(i - 0.5, color="white", lw=2.0)
    for s in c.spines.values(): s.set_visible(False)
    c.set_title("Posterior Probability That the Abundance Exceeds 10$^{-4}$ (Labels Scored Present)", fontsize=7.5, loc="left", pad=4); panel_label(c, "c")
    out = os.path.join(V3, "jhss", "figures", "fig_ladder.png"); fig.savefig(out, bbox_inches="tight", pad_inches=0.06); print("wrote", out); save(fig, "fig_ladder.png")


if __name__ == "__main__":
    main()
