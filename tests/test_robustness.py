"""Checks for the post-registration benchmarks (GJR-GARCH, range variance, relative GBM, overlay)."""

import sys
from dataclasses import replace
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).parent))
from analogue_risk import _core as core
from analogue_risk import model as M
from analogue_risk import robustness as Rb
from analogue_risk import stats as S
from analogue_risk import vol as V
from test_core import synthetic  # noqa: E402

CFG = replace(V.DAILY_W, min_hist=800, regime_len=200, k=10)


def test_gjr_filter_nests_garch():
    r = np.random.default_rng(0).normal(0, 0.01, 500)
    om, al, be, s0 = 2e-6, 0.08, 0.9, 1e-4
    s2, ll = core.garch_filter(r, om, al, be, s0, 0)
    g2, gl = V._gjr_filter(r, om, al, al, be, s0)
    assert np.allclose(s2, g2, rtol=1e-12) and abs(ll - gl) < 1e-8
    # a fall raises next-bar variance more than an equal rise when down > up
    up, _ = V._gjr_filter(np.array([0.02]), om, 0.02, 0.2, be, s0)
    dn, _ = V._gjr_filter(np.array([-0.02]), om, 0.02, 0.2, be, s0)
    assert abs((dn - up)[0] - 0.18 * 0.02**2) < 1e-15


def test_range_variance_known_values():
    e = np.exp
    df = pd.DataFrame(dict(open=[1, e(0.01)], high=[1, e(0.03)], low=[1, 1.0], close=[1, e(0.02)]))
    # overnight 0.01^2 + (0.03-0.02)(0.03-0.01) + (0-0.02)(0-0.01)
    assert np.allclose(V.range_variance(df), [0, 1e-4 + 2e-4 + 2e-4])
    flat = pd.DataFrame({k: [1, e(0.02)] for k in ("open", "high", "low", "close")})
    assert np.allclose(V.range_variance(flat), [0, 0.02**2])  # close-only bars: squared return


@pytest.mark.parametrize("f", [V.gjr, lambda d, fit: V.gbm_relative(d, fit, "tuned")])
def test_new_benchmarks_are_causal(f):
    df = synthetic(2500)
    a, b = 1900, 2100
    full, cut = (V.VolData(M.Market(x), CFG) for x in (df, df.iloc[:b]))
    assert np.allclose(f(full, full.fit_rows(a))[a:b], f(cut, cut.fit_rows(a))[a:b], equal_nan=True)


def test_matched_positions_have_the_stated_exposure_and_volatility():
    d = V.VolData(M.Market(synthetic(2500)), CFG)
    cal = 1500
    f = V.ewma(d, 20)
    o = Rb.matched_overlay(d, {"Analogue+HAR": f, "HAR": f}, cal)
    r, w = V.overlay(d, f, cal)
    bh = V.buy_hold(d)[cal:]
    assert o["average exposure"] == w[cal:].mean() <= 1
    c = r[cal:].std() / bh.std()
    assert np.isclose((c * bh).std(), r[cal:].std())
    assert np.isclose(o["max DD: same volatility"], S.max_drawdown(c * bh))
    # any constant position below 1 already cuts the drawdown, which is why H8 needs this benchmark
    assert o["max DD: same exposure"] > o["max DD: buy & hold"]
