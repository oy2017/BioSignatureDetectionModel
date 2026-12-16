"""A faster opacity sum for TauREx 3.3.2's AbsorptionContribution that gives bit-identical results.

In TauREx, AbsorptionContribution.prepare_each calls xsec.opacity(T, P, wngrid) once per layer and per gas: 1,000 calls for a 100-layer model with ten
gases. Each call finds the wavenumber filter again, finds the grid cell, gathers the four corner cross-sections with an index array and interpolates. In
the retrievals of the ladder this is about 80 % of the time of a forward model.

enable() replaces prepare_each by a version that does the same arithmetic in the same order, with the repeated work taken out:
  - the wavenumber filter of each opacity table is found once;
  - the grid cell of each layer is found with TauREx's own find_closest_pair, and the pressure cells are remembered (the pressure profile is fixed);
  - for each grid cell used, the corner cross-section x11 and the three differences that TauREx's bilinear formula forms from the corners,
        x11 - x21,   x21 - x11 + x12 - x22,   x11 - x12,
    are kept, and the layers that share a cell are interpolated together:
        out = x11 - Ps * (x11 - x21) - Ps * Ts * (x21 - x11 + x12 - x22) - Ts * (x11 - x12)
    with Ps and Ts the layer's fractional position in pressure and temperature, exactly as in taurex.util.math.interp_bilin_numpy (and its numba twin);
  - division by 10,000, multiplication by the mixing ratio, the np.interp onto the model grid where a table's grid differs from it, and the sum over
    gases follow as in TauREx.
Every floating-point operation on the spectrum is the one TauREx performs, on the same operands and in the same order, so the result is the same to the
last bit. Anything outside the plain case is passed to TauREx's own code: k-tables, an interpolation mode other than "linear", a table that is not
float64, and any layer at or beyond an edge of a table's pressure or temperature grid.

checks/fast_absorption_check.py compares whole spectra with and without the replacement, bit for bit.
"""
import math

import numpy as np
from taurex.cache import GlobalCache, OpacityCache
from taurex.contributions.absorption import AbsorptionContribution
from taurex.util import find_closest_pair

_ORIG = AbsorptionContribution.prepare_each
_STATE = {}          # id(opacity table) -> its filter, grids and kept cells
MAXCELLS = 400       # kept cells per table (4 arrays of the filtered grid each); cleared when exceeded


def _state(xsec, wngrid):
    st = _STATE.get(id(xsec))
    if st is not None and st["xsec"] is xsec and (st["wn"] is wngrid or np.array_equal(st["wn"], wngrid)): return st if st["ok"] else None
    st = dict(xsec=xsec, wn=wngrid.copy(), ok=False); _STATE[id(xsec)] = st
    try:
        grid = xsec.xsecGrid; tg = xsec.temperatureGrid; lp = xsec.logPressure; wg = xsec.wavenumberGrid
        if getattr(xsec, "_interp_mode", None) != "linear" or grid.dtype != np.float64 or tg.dtype != np.float64 or lp.dtype != np.float64 or grid.ndim != 3: return None
        filt = np.where((wg >= wngrid.min()) & (wg <= wngrid.max()))[0]
        st.update(grid=grid, tg=tg, lp=lp, filt=filt, same=bool(np.array_equal(wg.take(filt), wngrid)), wnf=wg[filt], pb=lp.min(), pt=lp.max(), tb=tg.min(), tt=tg.max(), pcell={}, cells={}, ok=True)
    except Exception: return None
    return st


def _fill(sigma, xsec, st, tprof, pprof, mix, wngrid):
    grid, tg, lp, filt = st["grid"], st["tg"], st["lp"], st["filt"]; groups = {}; tcell = {}; slow = []
    for i, (T, P) in enumerate(zip(tprof, pprof)):
        logp = math.log10(P)
        if not (st["pb"] <= logp < st["pt"] and st["tb"] <= T < st["tt"]): slow.append(i); continue          # at or beyond an edge of the table: TauREx's own branches
        pc = st["pcell"].get(logp)
        if pc is None: pc = st["pcell"][logp] = find_closest_pair(lp, logp)
        tc = tcell.get(T)
        if tc is None: tc = tcell[T] = find_closest_pair(tg, T)
        groups.setdefault((pc[0], pc[1], tc[0], tc[1]), []).append((i, T, logp))
    for i in slow: sigma[i] += xsec.opacity(tprof[i], pprof[i], wngrid) * mix[i]
    hold = None if st["same"] else GlobalCache()["opacity_hold"]
    for key, members in groups.items():
        p0, p1, t0, t1 = key; c = st["cells"].get(key)
        if c is None:
            if len(st["cells"]) >= MAXCELLS: st["cells"].clear()
            x11 = grid[p0, t0][filt].ravel(); x12 = grid[p0, t1][filt].ravel(); x21 = grid[p1, t0][filt].ravel(); x22 = grid[p1, t1][filt].ravel()
            c = st["cells"][key] = (x11, x11 - x21, x21 - x11 + x12 - x22, x11 - x12)
        x11, d1, d2, d3 = c; tmax = tg[t1]; tmin = tg[t0]; pmax = lp[p1]; pmin = lp[p0]; pdiff = pmax - pmin; tdiff = tmax - tmin
        rows = np.array([m[0] for m in members]); ps = np.array([(m[2] - pmin) / pdiff for m in members], dtype=np.float64)[:, None]; ts = np.array([(m[1] - tmin) / tdiff for m in members], dtype=np.float64)[:, None]
        out = (x11[None, :] - ps * d1[None, :] - (ps * ts) * d2[None, :] - ts * d3[None, :]) / 10000
        if not st["same"]:
            out = np.array([np.interp(wngrid, st["wnf"], o) if hold else np.interp(wngrid, st["wnf"], o, left=0.0, right=0.0) for o in out])
        sigma[rows] += out * np.array([mix[r] for r in rows])[:, None]


def _prepare_each(self, model, wngrid):
    self._ngrid = wngrid.shape[0]; self._use_ktables = GlobalCache()["opacity_method"] == "ktables"
    if self._use_ktables: yield from _ORIG(self, model, wngrid); return
    self._opacity_cache = OpacityCache(); self.weights = None; sigma = None; tprof = model.temperatureProfile; pprof = model.pressureProfile
    for gas in model.chemistry.activeGases:
        mix = model.chemistry.get_gas_mix_profile(gas); xsec = self._opacity_cache[gas]
        if sigma is None: sigma = np.zeros(shape=(self._nlayers, self._ngrid))
        else: sigma[...] = 0.0
        st = _state(xsec, wngrid)
        if st is None:
            for i, (T, P) in enumerate(zip(tprof, pprof)): sigma[i] += xsec.opacity(T, P, wngrid) * mix[i]
        else: _fill(sigma, xsec, st, tprof, pprof, mix, wngrid)
        self.sigma_xsec = sigma
        yield gas, sigma


def enable(): AbsorptionContribution.prepare_each = _prepare_each


def disable(): AbsorptionContribution.prepare_each = _ORIG


def enabled(): return AbsorptionContribution.prepare_each is _prepare_each
