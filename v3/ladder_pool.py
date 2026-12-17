"""Likelihood of one ladder retrieval for the processes of a pool (nestle's parallel evaluation, used by nestle_resume.resume).

Each process of the pool builds the model of the run once, as ladder_retrieval.retrieve does (same target, same rung, same opacity sum), and then
returns the log-likelihood of the parameter vectors it is sent. The arithmetic is that of retrieve's own likelihood.
"""
import numpy as np

_P = {}


def init(pl, prec, rung, obs, fast):
    import warnings; warnings.filterwarnings("ignore")
    import ladder_retrieval as L
    if fast:
        import fast_absorption; fast_absorption.enable()
    r, o, sig, meas, edges = L.target(pl, prec); tm, names, lo, hi, put, free = L.setup(r, rung)
    _P.update(L=L, tm=tm, put=put, k=names.index("offset"), edges=edges, obs=o if obs is None else obs, sig=sig, lo=lo, hi=hi)


def prior(u): return _P["lo"] + u * (_P["hi"] - _P["lo"])


def loglike(x):
    P = _P
    try: y = P["L"].spectrum(P["tm"], P["put"], x, P["k"], P["edges"])
    except Exception: return -1e10
    if y is None: return -1e10
    ll = -0.5 * np.sum(((P["obs"] - y) / P["sig"]) ** 2)
    return float(ll) if np.isfinite(ll) else -1e10
