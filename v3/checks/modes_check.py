"""Does the posterior of a nested-sampling run consist of one connected region, or of separate modes?

Random-slice sampling keeps the share of each separate mode less well than rejection sampling does (checks/dynesty_check.py), so a run made with it is
used only after this check. For a saved run (results/ladder/samples/<tag>.npz) the script
  - draws M points from the posterior by weight, scales each parameter by its posterior spread, and joins the points by single linkage; it reports the
    largest and the median length of the joins, and the posterior share of the smaller side of every join longer than 5 times the median. A separate
    mode shows as a long join with a share on both sides; a single region shows no long join, or long joins that cut off single points only;
  - for a dynesty run with its save file (<tag>.dynesty.save.done), takes the points alive at every 250th iteration, turns them to their principal
    axes and reports the widest empty interval along any axis (the five outermost points on each side left out) as a share of the range, against the
    same quantity for 100 Gaussian points in as many dimensions. Where it exceeds the 99th percentile of the reference, the live points are split in
    two groups (k-means) and each group is followed: its number of points and the highest likelihood found in it, against the likelihood threshold;
  - reports the number of ellipsoids of dynesty's bounds through the run;
  - without a save file, joins the 100 points around several stages of the run instead.

Result of 17 December 2026 for WASP-39b_jwst_L5 (dynesty, random slices, 45 slices, 100 live points; 7,277 iterations, 1,810,474 calls):
  posterior: 883 distinct points of 3,000 drawn; longest join 2.5 times the median; no join longer than 5 times the median. One region.
  live points through the run: the widest empty interval exceeds the reference's 99th percentile (0.18 of the range) at iterations 750, 1,250, 2,250,
  2,500 and 5,000; only at 2,250 and 2,500 does it divide the points in two groups of more than 14 (48 and 52 at iteration 2,250). Both groups
  are metal-rich solutions (medians log H2O -1.4 and -0.9, T 841 and 844 K) with ln L between -665 and -637. The first had no point left at
  iteration 2,800: the threshold had passed the highest likelihood found in it (-632). The second is the region in which the nestle run had stopped
  accepting (highest ln L there -592); the run left it for the solution of the final posterior (log H2O -4.1; ln L of the last live points -463.8 to
  -461.4). The group that died out lies 170 units of ln L below the posterior, so its share of the posterior is nil whatever the slice sampler
  did to its share of live points.
  bounds: 372 made; one ellipsoid in all but 14 (two ellipsoids, used between iterations 980 and 4,286); one ellipsoid from there to the end.

Usage: python checks/modes_check.py WASP-39b_jwst_L5 [M]
       python checks/modes_check.py --all
"""
import os
import sys

import numpy as np
from scipy.cluster.hierarchy import fcluster, linkage
from scipy.cluster.vq import kmeans2

V3 = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, V3); S = os.path.join(V3, "results", "ladder", "samples")


def joins(X, w=None, label=""):
    sd = X.std(axis=0); sd[sd == 0] = 1.0; Y = (X - X.mean(axis=0)) / sd; Z = linkage(Y, "single"); d = Z[:, 2]; med = float(np.median(d)); n = len(Y); w = np.full(n, 1.0 / n) if w is None else w / w.sum(); out = []
    for t in sorted(set(d[d > 5 * med]), reverse=True)[:5]:
        c = fcluster(Z, t * (1 - 1e-9), "distance"); sh = np.sort([w[c == k].sum() for k in np.unique(c)])[::-1]; out.append((t / med, len(sh), float(1 - sh[0])))
    print(f"{label:34s} {n:5d} points; longest join {d.max() / med:5.1f} x the median; joins longer than 5 x the median: {int((d > 5 * med).sum())}"
          + ("; share outside the largest piece when cut there: " + ", ".join(f"{s:.4f} ({k} pieces at {r:.1f} x)" for r, k, s in out) if out else ""))
    return dict(longest_join=float(d.max() / med), long_joins=int((d > 5 * med).sum()), share_outside=float(max((s for _, _, s in out), default=0.0)))


def gap(Y):
    """Widest empty interval along a principal axis, the five outermost points on each side left out: (share of the range, axis, points on the smaller side)."""
    Y = Y - Y.mean(0); P = Y @ np.linalg.svd(Y, full_matrices=False)[2].T; g = []
    for k in range(P.shape[1]):
        x = np.sort(P[:, k]); d = np.diff(x); j = int(np.argmax(d[5:-5])) + 5; g.append((d[j] / (x[-6] - x[5]), k, min(j + 1, len(x) - j - 1)))
    return max(g)


def check(tag, M=3000):
    """Prints the check of one run and returns its summary: the joins of the posterior, and the largest second group of live points with the
    difference between the highest ln L of the final live points and the highest ln L found in that group (how far below the posterior it lay)."""
    z = np.load(os.path.join(S, tag + ".npz"), allow_pickle=True); X = z["samples"].astype(float); w = z["weights"] / z["weights"].sum(); lv = z["logvol"]; ll = z["logl"]
    print(f"{tag}: {len(X)} saved points, {X.shape[1]} parameters; effective posterior points {1 / np.sum(w ** 2):.0f}")
    rs = np.random.RandomState(0); i = rs.choice(len(X), M, p=w); u = np.unique(i); out = dict(tag=tag, ndim=int(X.shape[1]), n_eff=float(1 / np.sum(w ** 2)), **joins(X[u], np.bincount(i, minlength=len(X))[u].astype(float), "posterior (distinct points drawn)")); out.update(two_groups=0, group_points=0, group_dlnl=None, group_h2o=None, main_h2o=None)
    f = os.path.join(S, tag + ".dynesty.save.done")
    if os.path.exists(f):
        import dynesty
        r = dynesty.NestedSampler.restore(f).results; it = np.asarray(r.samples_it); n = int(r.nlive); N = int(r.niter); U = np.asarray(r.samples_u)
        # a point is alive at iteration j if it was made by then and dies at or after j; the rows are in order of death, the last nlive being the final live points
        death = np.r_[np.arange(N), np.full(len(it) - N, N)]; ll = np.asarray(r.logl); lo = z["lo"]; hi = z["hi"]; names = list(z["names"]); rs = np.random.RandomState(1)
        ref = np.percentile([gap(rs.randn(n, U.shape[1]))[0] for _ in range(200)], [50, 99]); print(f"widest empty interval along a principal axis, {n} Gaussian points in {U.shape[1]} dimensions: median {ref[0]:.3f}, 99th percentile {ref[1]:.3f} of the range")
        for j in list(range(250, N, 250)) + [N]:
            a = np.where((it <= j) & (death >= j))[0]; g = gap(U[a])
            if g[0] <= ref[1]: continue
            print(f"iteration {j} (ln X = {-j / n:.1f}, threshold ln L {ll[min(j, N - 1)]:.1f}): widest empty interval {g[0]:.3f} of the range, {g[2]} points on the smaller side")
            if g[2] < 15: continue
            mu = U[a].mean(0); sd = U[a].std(0); _, lab = kmeans2((U[a] - mu) / sd, 2, seed=3, minit="++"); cen = np.array([((U[a] - mu) / sd)[lab == k].mean(0) for k in (0, 1)])
            small = int(np.argmin([(lab == 0).sum(), (lab == 1).sum()])); out["two_groups"] += 1
            if (lab == small).sum() >= out["group_points"]:
                th = lo + U[a] * (hi - lo); h = names.index("H2O"); out.update(group_points=int((lab == small).sum()), group_iteration=int(j), group_dlnl=float(ll[-n:].max() - ll[a][lab == small].max()), group_h2o=float(np.median(th[lab == small][:, h])), main_h2o=float(np.median(th[lab != small][:, h])))
            for k in (0, 1): print(f"    group {k}: {int((lab == k).sum())} points, ln L up to {ll[a][lab == k].max():.1f}; medians " + ", ".join(f"{nm} {v:.2f}" for nm, v in zip(names, np.median((lo + U[a] * (hi - lo))[lab == k], 0))))
            for jj in range(j + 100, min(j + 1100, N), 100):
                b = np.where((it <= jj) & (death >= jj))[0]; l = ((((U[b] - mu) / sd)[:, None, :] - cen[None]) ** 2).sum(-1).argmin(1)
                print(f"    iteration {jj}: threshold ln L {ll[jj]:.1f}; " + "; ".join(f"nearer group {k}: {int((l == k).sum())} points" + (f", ln L up to {ll[b][l == k].max():.1f}" if (l == k).any() else "") for k in (0, 1)))
        print(f"ln L of the last live points: {ll[-n:].min():.1f} to {ll[-n:].max():.1f}")
        nb = np.array([getattr(b, "nells", 1) for b in r.bound]); sb = np.asarray(r.samples_bound); m = np.isin(sb, np.where(nb > 1)[0])
        print(f"bounds made: {len(nb)}; with more than one ellipsoid: {int((nb > 1).sum())} (at most {nb.max()})" + (f", used between iterations {it[m].min()} and {it[m].max()}" if m.any() else ""))
    else:
        for lx in (-5, -10, -15, -20, -30, -40):
            j = int(np.searchsorted(-lv, -lx))
            if j < len(X) - 100: a = np.argsort(ll)[j:j + 100]; joins(X[np.sort(a)], None, f"about alive at ln X = {lx}")
    return out


def main():
    """One tag: the check of that run. --all: every finished dynesty run (<tag>.dynesty.save.done) that results/ladder/modes_check.jsonl does not hold yet;
    the summaries are appended to that file, which checks/ladder_tables.py reads."""
    import json
    J = os.path.join(V3, "results", "ladder", "modes_check.jsonl"); have = {json.loads(s)["tag"] for s in open(J)} if os.path.exists(J) else set()
    if sys.argv[1] == "--all":
        import glob
        tags = sorted(os.path.basename(f)[:-len(".dynesty.save.done")] for f in glob.glob(os.path.join(S, "*.dynesty.save.done")) if not f.endswith(".t0.done")); tags = [t for t in tags if t not in have and os.path.exists(os.path.join(S, t + ".npz"))]
    else: tags = [sys.argv[1]]
    for t in tags:
        r = check(t, int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[1] != "--all" else 3000); print()
        if t not in have: open(J, "a").write(json.dumps(r) + "\n")


if __name__ == "__main__":
    main()
