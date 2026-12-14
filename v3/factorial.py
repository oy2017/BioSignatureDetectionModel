"""The 2^4 factorial of the matched ensemble's four changes (REVISION2_PLAN.md, E1; REVISION_EXPECTATIONS.md, AG1 to AG8).

Factors, each at the original level (-) and the matched ensemble's level (+):
  P  training population: POP-III as re-implemented (-) / the correlated plus broad population of Section 2.10 (+).
  I  input and noise: fixed (-): one model on all 104 bins, normalised per spectrum, trained at each training planet's own Tier-1 noise
     (the published recipe, alfnoor_faithful.do_fit); a test spectrum is read through its reduction's mask with the flat fill.
     Matched (+): learners trained per reduction on its measured bins at its real errors, scaled to the planet, half the rows muted,
     with the amplitude feature (round3_learner.draw).
  T  thresholds: original (-): 0.5 on each learner, majority of four with two votes a split; 0.5 on the networks' mean probability.
     Calibrated (+): per gas on the 15 % of rows held out from training, the highest balanced accuracy at a false-present rate of at most 10 %
     (round3_learner.thresholds); for the four learners the threshold is on the mean of their probabilities.
  A  architecture: four scikit-learn learners per gas (-) / five networks of 256 and 128 units predicting the four labels together (+).
Thresholds are applied after training, so eight trained configurations give the sixteen cells. Every configuration trains on the same 85 % of
its rows and reads identical test spectra: the grid models through each reduction's mask with the noise draws of goyal_test.run_frozen and
round3_learner.run (the same seeds, so the spectra are those of Table 13).

--size equal (default): P+ is subsampled to POP-III's number of rows, so the population factor does not carry a larger training set.
--size full: P+ at its full size; with --configs P+I+A+ this is the frozen matched ensemble itself (round3_learner.fit_mlp, same seeds).

Usage: python factorial.py [--size equal|full] [--configs P-I-A- ...] [--cond rainout local crossfield] [--seed-offset k] [--jobs N] [--smoke n]
Writes results/factorial/<size>[_seed<k>]/{votes_<cond>.csv.gz, real.csv, thresholds.csv}; a design is named like P+I-T+A-.
"""
import argparse
import os
import sys
import warnings

import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from sklearn.neural_network import MLPClassifier

warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0, HERE)
from bin_spectra import bin_native  # noqa: E402
from common import DATA, RESULTS, SEED  # noqa: E402
import alfnoor_faithful as AF  # noqa: E402
import alfnoor_trust as AT  # noqa: E402
import jwst_to_ariel as J  # noqa: E402
import matched_learner as ML  # noqa: E402
import round3_learner as RL  # noqa: E402

OUT = os.path.join(RESULTS, "factorial"); GRIDS = os.path.join(RESULTS, "goyal_test"); MOLS = ML.MOLS; DRAWS = RL.DRAWS; MEMBERS = RL.MEMBERS; COPIES = RL.COPIES
CONFIGS = [f"P{p}I{i}A{a}" for p in "-+" for i in "-+" for a in "-+"]
COLS = ["name", "p_radius", "p_mass", "atm temperature", "s temperature", "s radius", "s mass", "sma", "tier1_transits", "modulation_5H"] + [f"atm {m}" for m in MOLS]


def population(level, size):
    """Noise-free 104-bin spectra and parameters. '-': POP-III; '+': correlated plus broad, subsampled to POP-III's size when size is 'equal'."""
    wl = np.load(os.path.join(DATA, "native_wl.npy")); e, _ = J.tier3_layout(); Xs, Ps = [], []
    for folder, stem in ((AF.DIRS["faithful"], "pop3"),) if level == "-" else ((os.path.join(DATA, "correlated"), "correlated"), (os.path.join(DATA, "broad"), "broad")):
        X = np.load(os.path.join(folder, f"{stem}_native.npy")).astype(float); P = pd.read_parquet(os.path.join(folder, f"{stem}_params.parquet")); ok = np.isfinite(X).all(1); Xs.append(bin_native(X[ok], wl, e)); Ps.append(P[ok][COLS])
    X, P = np.vstack(Xs), pd.concat(Ps, ignore_index=True)
    if level == "+" and size == "equal":
        n = int(np.isfinite(np.load(os.path.join(AF.DIRS["faithful"], "pop3_native.npy"), mmap_mode="r")).all(1).sum()); k = np.sort(np.random.default_rng(SEED + 2024).choice(len(X), n, replace=False)); X, P = X[k], P.iloc[k].reset_index(drop=True)
    return X, P, AF.sigma(P, e, "radiometric")


def labels(P):
    return (P[[f"atm {m}" for m in MOLS]].to_numpy() > -4).astype(int)


def holdout(n):
    return np.random.default_rng(SEED + 77).uniform(size=n) < 0.15     # the same rule as round3_learner.fit_mlp


def fit_nets(feat, Y, hold, seed):
    """Five networks, each on COPIES fresh draws of the training rows; feat(rows, rng) -> features. Returns prob(Z) and the calibrated thresholds."""
    nets = []
    for k in range(MEMBERS):
        rng = np.random.default_rng(seed + k); Z = np.vstack([feat(~hold, rng) for _ in range(COPIES)]); y = np.tile(Y[~hold], (COPIES, 1))
        nets.append(MLPClassifier((256, 128), batch_size=256, early_stopping=True, n_iter_no_change=6, max_iter=60, random_state=seed + k).fit(Z, y))
    prob = lambda Z: np.mean([n.predict_proba(Z) for n in nets], axis=0); return prob, RL.thresholds(prob(feat(hold, np.random.default_rng(seed + 99))), Y[hold])


def fit_four(feat, Y, hold, seed, o):
    """The four scikit-learn learners per gas on one draw of the training rows (as round3_learner.fit_vote). Returns votes(Z) (0 to 4), prob(Z) (mean of the four) and thresholds on that mean."""
    Z = feat(~hold, np.random.default_rng(seed)); L = {m: [mk().fit(Z, Y[~hold, i]) for mk in ML.MAKERS(o).values()] if Y[~hold, i].min() != Y[~hold, i].max() else None for i, m in enumerate(MOLS)}
    def both(Zt):
        V = np.zeros((len(Zt), len(MOLS))); Pm = np.zeros((len(Zt), len(MOLS)))
        for i, m in enumerate(MOLS):
            if L[m] is None: continue
            V[:, i] = np.sum([c.predict(Zt) for c in L[m]], axis=0); Pm[:, i] = np.mean([AT.prob(c, Zt) for c in L[m]], axis=0)
        return V, Pm
    return both, RL.thresholds(both(feat(hold, np.random.default_rng(seed + 99)))[1], Y[hold])


def cells(cfg, V, Pm, t):
    """The two threshold levels of one trained configuration: {design: (present, absent, prob)} per gas index."""
    out = {}
    for T in "-+":
        d = f"{cfg[:4]}T{T}{cfg[4:]}"
        if T == "+": pr = (Pm >= t[None, :]).astype(float); ab = 1.0 - pr
        elif V is None: pr = (Pm >= 0.5).astype(float); ab = 1.0 - pr
        else: pr = (V >= 3).astype(float); ab = (V <= 1).astype(float)
        out[d] = (pr, ab, Pm)
    return out


def fit_fixed(cfg, X, P, S, seed, o):
    """I-: one model for all reductions, trained on all 104 bins at each row's own Tier-1 noise, normalised per spectrum."""
    Y = labels(P); hold = holdout(len(X)); feat = lambda rows, rng: AT.norm(X[rows] + rng.normal(0, 1, (int(rows.sum()), X.shape[1])) * S[rows])
    if cfg.endswith("A+"):
        prob, t = fit_nets(feat, Y, hold, seed); return (lambda Z: (None, prob(Z))), t
    return fit_four(feat, Y, hold, seed, o)


def fit_matched(cfg, X, P, meas, e, md, noise, seed, o, frozen):
    """I+: learners for one reduction and precision. With frozen=True and A+, the call is round3_learner.fit_mlp itself."""
    Y = labels(P); mod = P["modulation_5H"].to_numpy(); hold = holdout(len(X)); feat = lambda rows, rng: RL.draw(X[rows], mod[rows], meas, e, md, noise, rng)
    if cfg.endswith("A+"):
        if frozen:
            dec, t = RL.fit_mlp(X, P, meas, e, md, noise, seed); return (lambda Z: (None, np.column_stack([dec(Z)[m][2] for m in MOLS]))), np.array([t[m] for m in MOLS])
        prob, t = fit_nets(feat, Y, hold, seed); return (lambda Z: (None, prob(Z))), t
    return fit_four(feat, Y, hold, seed, o)


def run(j, i, prec, configs, pops, fixed, grids, o, frozen):
    batch, pl, labs, x, err, filled, s, md = j; meas = ~filled; e = np.nan_to_num(err[meas]); e = np.sqrt(e ** 2 + s[meas] ** 2) if prec == "Tier-1" else e; noise = float(np.sqrt(np.mean(e ** 2))); seed = SEED + 5000 + 10 * i + (0 if prec == "JWST" else 3) + 100000 * o
    Xr = x[None, :] if prec == "JWST" else J.noise_draws(x, s, DRAWS, seed=405 + i); tests = {"real": Xr}
    for cond, G in grids.items():
        if pl not in G: continue
        r = np.random.default_rng(SEED + 1700 + i + (0 if prec == "JWST" else 5000)); B = G[pl].copy(); B[:, filled] = B[:, meas].mean(1, keepdims=True); B[:, meas] += r.normal(0, 1, (len(B), meas.sum())) * e
        if prec == "Tier-1": B[:, filled] += r.normal(0, 1, (len(B), filled.sum())) * s[filled]
        tests[cond] = B
    votes, real, thr = [], [], []
    for cfg in configs:
        X, P, S = pops[cfg[1]]
        if cfg[3] == "-": both, t = fixed[cfg]; feat = AT.norm
        else: both, t = fit_matched(cfg, X, P, meas, e, md, noise, seed, o, frozen); feat = lambda Z: ML.features(Z, meas, noise, True)
        thr.append(dict(planet=pl, precision=prec, config=cfg, **dict(zip(MOLS, t))))
        for name, Zt in tests.items():
            V, Pm = both(feat(Zt))
            for d, (pr, ab, p) in cells(cfg, V, Pm, t).items():
                for k, m in enumerate(MOLS):
                    if name == "real":
                        if labs.get(m) is None: continue
                        real.append(dict(batch=batch, planet=pl, precision=prec, molecule=m, design=d, label=labs[m], present=pr[:, k].mean(), absent=ab[:, k].mean(), prob=p[:, k].mean(), credit=(pr[:, k] if labs[m] == "present" else ab[:, k]).mean() + 0.5 * (1 - pr[:, k] - ab[:, k]).mean()))
                    else:
                        votes.append(pd.DataFrame(dict(cond=name, batch=batch, planet=pl, precision=prec, molecule=m, design=d, row=np.arange(len(Zt)), present=pr[:, k], absent=ab[:, k], prob=np.round(p[:, k], 4))))
    print(pl, prec, flush=True); return votes, real, thr


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--size", default="equal", choices=["equal", "full"]); ap.add_argument("--configs", nargs="*", default=CONFIGS); ap.add_argument("--cond", nargs="*", default=["rainout", "local", "crossfield"])
    ap.add_argument("--jobs", type=int, default=8); ap.add_argument("--seed-offset", type=int, default=0); ap.add_argument("--smoke", type=int, default=0); ap.add_argument("--tag", default=""); a = ap.parse_args(); o = a.seed_offset
    out = os.path.join(OUT, a.size + (f"_seed{o}" if o else "") + a.tag + ("_smoke" if a.smoke else "")); os.makedirs(out, exist_ok=True)
    pops = {lv: population(lv, a.size) for lv in sorted({c[1] for c in a.configs})}; print({k: v[0].shape for k, v in pops.items()}, flush=True)
    fx = [c for c in a.configs if c[3] == "-"]; F = Parallel(n_jobs=min(a.jobs, max(1, len(fx))))(delayed(fit_fixed)(c, *pops[c[1]], SEED + 4000 + 100000 * o, o) for c in fx); fixed = dict(zip(fx, F)); print("fixed-input models fitted", fx, flush=True)
    grids = {c: dict(np.load(os.path.join(GRIDS, f"grid_{c}.npz"))) for c in a.cond}; L = ML.jobs_list(); n = len(L); L = L + RL.independent()
    task = [(j, i, "JWST") for i, j in enumerate(L)] + [(j, i, "Tier-1") for i, j in enumerate(L[:n])]
    if a.smoke: task = [t for t in task if t[1] < a.smoke]
    R = Parallel(n_jobs=a.jobs, verbose=5)(delayed(run)(j, i, p, a.configs, pops, fixed, grids, o, a.size == "full") for j, i, p in task)
    V = [v for r in R for v in r[0]]
    if V:
        V = pd.concat(V)
        for c, q in V.groupby("cond"): q.drop(columns="cond").to_csv(os.path.join(out, f"votes_{c}.csv.gz"), index=False)
    pd.DataFrame([x for r in R for x in r[1]]).to_csv(os.path.join(out, "real.csv"), index=False); pd.DataFrame([x for r in R for x in r[2]]).to_csv(os.path.join(out, "thresholds.csv"), index=False); print("done", out, flush=True)


if __name__ == "__main__":
    main()
