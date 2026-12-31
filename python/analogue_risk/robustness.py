"""Post-registration checks of the registered claims: `python -m analogue_risk.robustness`.

None of this was pre-registered. It asks whether each claim survives a fairer comparison, and
writes only to results/robustness/, so the registered tables stay as they were:
  fair_volatility   the registered models plus GJR-GARCH, gradient boosting posed like the analogue,
                    and the kernel analogue combined with HAR (exploratory)
  range_volatility  the daily series again, with range-based variance as target and input (without
                    the currencies: Yahoo's highs and lows for them contain impossible prices, e.g.
                    EUR/USD at 0.76 on 2012-01-27, and closes-only cleaning cannot catch those)
  comparisons       paired tests on both, one value per series and one per asset
  panel_dm          Diebold-Mariano tests on the cross-sectional mean loss of each day
  overlay_matched   volatility targeting vs a constant position with the same exposure or volatility
  inference         H1-H8 with one value per asset, and confidence intervals for the null results
"""

import argparse
import os
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import replace

import numpy as np
import pandas as pd
from scipy import stats as st

from . import experiments as X
from . import hypotheses as H
from . import model as M
from . import stats as S
from . import vol as V

SETS = ("development", "confirmatory")
OUT = X.ROOT / "robustness"
PAIRS = (  # (model, reference)
    ("Analogue", "HAR"),
    ("Analogue+HAR", "HAR"),
    ("Kernel+HAR", "HAR"),
    ("Kernel+HAR", "Analogue+HAR"),
    ("GJR", "HAR"),
    ("GBM", "HAR"),
    ("GBM (log ratio)", "HAR"),
    ("GBM (gamma, small)", "HAR"),
    ("GBM (gamma, tuned)", "HAR"),
    ("GBM (gamma, tuned)", "Analogue"),
)


def forecast_all(d, bounds, range_based=False):
    """Every model's walk-forward forecast. With a range-based target the GARCH models are
    bias-corrected too, since the two variance measures differ in level (EWMA is left as is)."""
    n = len(d.r)
    F, _ = V.walk_forward(d, bounds)
    kern, _, _ = V.analogue(d, replace(d.vc, bandwidth=0.6))
    raw = {k: np.full(n, np.nan) for k in ("GJR", "GBM (gamma, small)", "GBM (gamma, tuned)")}
    F["Kernel"] = X._bias_correct(d, kern, bounds)
    F["Kernel+HAR"], F["GBM (log ratio)"] = np.full(n, np.nan), np.full(n, np.nan)
    for a, b in bounds:
        fit = d.fit_rows(a)
        one = [(a, b)]
        F["Kernel+HAR"][a:b] = X._bias_correct(d, (kern + V.har(d, fit)) / 2, one)[a:b]
        F["GBM (log ratio)"][a:b] = X._bias_correct(d, V.gbm_relative(d, fit, "log"), one)[a:b]
        raw["GBM (gamma, small)"][a:b] = V.gbm_relative(d, fit, "small")[a:b]
        raw["GBM (gamma, tuned)"][a:b] = V.gbm_relative(d, fit, "tuned")[a:b]
        g = V.gjr(d, fit)
        raw["GJR"][a:b] = (X._bias_correct(d, g, one) if range_based else g)[a:b]
        if range_based:
            F["GARCH"][a:b] = X._bias_correct(d, V.garch(d, fit)[0], one)[a:b]
    return F | raw


def matched_overlay(d, F, cal):
    """Maximum drawdown and Sharpe ratio of volatility targeting against constant positions with the
    same average exposure and with the same volatility (both known only in hindsight)."""
    bh = V.buy_hold(d)[cal:]
    out = {"max DD: buy & hold": S.max_drawdown(bh), "Sharpe: buy & hold": S.sharpe(bh, d.mkt.ppy)}
    for k in ("Analogue+HAR", "HAR"):
        r, w = V.overlay(d, F[k], cal)
        r, w = r[cal:], w[cal:]
        out |= {
            f"max DD: vol target {k}": S.max_drawdown(r),
            f"Sharpe: vol target {k}": S.sharpe(r, d.mkt.ppy),
        }
        if k == "Analogue+HAR":
            out["average exposure"] = w.mean()
            out["max DD: same exposure"] = S.max_drawdown(w.mean() * bh)
            out["max DD: same volatility"] = S.max_drawdown(r.std() / bh.std() * bh)
    return out


def one_series(universe, name, hourly):
    """All per-series work; returns rows for each table and each day's mean loss by model."""
    u = X.UNIVERSES[universe]
    X.UNIVERSES["_one"] = {
        g: {k: v for k, v in u[g].items() if k == name and hourly == (g == "hourly")}
        for g in ("hourly", "daily")
    }
    df, _ = X.load("_one")[name]
    mkt = M.Market(df)
    res = dict(fair=[], range=[], overlay=[], daily={})
    for vc in [V.HOURLY] if hourly else [V.DAILY_W, V.DAILY_M]:
        cal, bounds = X.split(mkt.n, vc.warmup)
        for table in ("fair",) if hourly or "/" in name else ("fair", "range"):
            d = V.VolData(mkt, vc, r2=V.range_variance(df) if table == "range" else None)
            F = forecast_all(d, bounds, table == "range")
            ok = X.valid_rows(d, cal)
            for f in F.values():
                ok &= np.isfinite(f)
            q = {k: V.qlike(d.realised[ok], f[ok]) for k, f in F.items()}
            mcs = S.model_confidence_set(q, block=2 * vc.h)
            for k in F:
                m = q[k].mean()
                res[table].append(
                    dict(set=universe, series=f"{name} (h={vc.h})", asset=name, model=k, QLIKE=m)
                    | {"QLIKE / HAR": m / q["HAR"].mean(), "MCS p (QLIKE)": mcs[k]}
                )
            L = pd.DataFrame(q, index=df.index[ok])
            res["daily"][table, vc.h] = L.groupby(L.index.floor("D")).mean() / L["HAR"].mean()
            if table == "fair" and vc.h != 22:
                res["overlay"].append(dict(set=universe, asset=name) | matched_overlay(d, F, cal))
    return res


# ---------------------------------------------------------------- tests across series


def comparisons(t, target):
    rows = []
    for u, g in t.groupby("set", sort=False):
        q = np.log(g.pivot(index=["asset", "series"], columns="model", values="QLIKE"))
        for a, b in PAIRS:
            r = q[a] - q[b]
            by = r.groupby("asset").mean()
            lo, hi = st.t.interval(0.9, len(by) - 1, by.mean(), by.sem())
            rows.append(
                {
                    "set": u,
                    "target": target,
                    "model": a,
                    "vs": b,
                    "median ratio": np.exp(r.median()),
                    "lower loss": f"{int((r < 0).sum())}/{len(r)}",
                    "p (series)": H.wilcoxon(r),
                    "p (asset)": H.wilcoxon(by),
                    "90% CI low": np.exp(lo),
                    "90% CI high": np.exp(hi),
                }
            )
    return rows


def panel_dm(daily):
    """daily: {(set, hourly, asset, table, h): mean loss by day, relative to HAR's average}."""
    rows = []
    for u in SETS:
        for hourly, table, freq, lag in (
            (True, "fair", "hourly", 5),
            (False, "fair", "daily", 30),
            (False, "range", "daily, range-based", 30),
        ):
            fr = [v for (s, hr, _, t, _), v in daily.items() if (s, hr, t) == (u, hourly, table)]
            for a, b in PAIRS:
                x = pd.concat([f[b] - f[a] for f in fr], axis=1, sort=True).mean(axis=1).to_numpy()
                t = x.mean() / np.sqrt(S.newey_west_var(x, lag))
                rows.append(
                    {"set": u, "frequency": freq, "model": a, "vs": b, "days": len(x)}
                    | {"mean gain (% of HAR loss)": 100 * x.mean(), "DM stat": t, "p": 2 * st.norm.sf(abs(t))}
                )
    return rows


def inference(overlay):
    """The registered endpoints from the registered tables, with one value per asset."""
    rows = []
    for u in SETS:
        res = X.ROOT if u == "development" else X.ROOT / u
        read = lambda f, col, v: pd.read_csv(res / f"{f}.csv").pivot(index="series", columns=col, values=v)
        q, ll = read("e2_volatility", "model", "QLIKE"), read("e4_tail", "model", "log-loss")
        e8 = pd.read_csv(res / "e8_var.csv")
        fz = e8[e8.alpha == 0.025].pivot(index="series", columns="model", values="FZ0")
        e3 = pd.read_csv(res / "e3_ablation.csv").set_index("series").drop("mean")
        x = {
            "H1": read("e1_direction_skill", "embedding", "IC long")["m=4"],
            "H2": np.log(q["Analogue+HAR"] / q["HAR"]),
            "H3": np.log(q["Analogue"] / q["HAR"]),
            "H4": np.log(e3["Gaussian kernel (bw 0.6)"]),
            "H5": np.log(q["GBM"] / q["HAR"]),
            "H6": np.log(ll["Hawkes"] / ll["Poisson (v1)"]),
            "H7": fz["Blend"] - fz["FHS"],
        }
        reg = pd.read_csv(res / "hypotheses.csv").set_index("id")
        part = []
        for h, v in x.items():
            by = v.groupby(v.index.str.split(" (", regex=False).str[0]).mean()
            p = (
                st.ttest_1samp(by, 0).pvalue
                if h == "H1"
                else H.wilcoxon(by, "less" if h in ("H4", "H6") else "two-sided")
            )
            ci = np.array(st.t.interval(0.9, len(by) - 1, by.mean(), by.sem()))
            if h not in ("H1", "H7"):
                ci = np.exp(ci) - 1  # relative difference in loss
            part.append(
                {"set": u, "id": h, "assets": len(by), "registered p": reg.p[h], "p (asset)": p}
                | {"90% CI low": ci[0], "90% CI high": ci[1], "equivalence margin": np.abs(ci).max()}
            )
        o = overlay[overlay.set == u]
        for ref in ("buy & hold", "same exposure", "same volatility"):
            win = int((o["max DD: vol target Analogue+HAR"] > o[f"max DD: {ref}"]).sum())
            part.append(
                {
                    "set": u,
                    "id": f"H8 vs {ref}",
                    "assets": len(o),
                    "registered p": reg.p["H8"] if "hold" in ref else np.nan,
                }
                | {"p (asset)": st.binomtest(win, len(o), 0.5, alternative="greater").pvalue, "wins": win}
            )
        family = part[:8]  # H1-H7 and H8 as registered
        for r, adj in zip(family, H.holm([r["p (asset)"] for r in family])):
            r["Holm p (asset)"] = adj
        rows += part
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=max(1, (os.cpu_count() or 2) - 1))
    a = ap.parse_args()
    # one series per process: nested thread pools only slow each other down
    os.environ |= {"RAYON_NUM_THREADS": "1", "OMP_NUM_THREADS": "1"}
    todo = [(u, n, g == "hourly") for g in ("hourly", "daily") for u in SETS for n in X.UNIVERSES[u][g]]
    t0, done = time.time(), {}
    with ProcessPoolExecutor(a.jobs) as pool:
        jobs = {pool.submit(one_series, *k): k for k in todo}
        for j in as_completed(jobs):
            done[jobs[j]] = j.result()
            print(f"  {jobs[j][1]} done ({len(done)}/{len(todo)}, {time.time() - t0:.0f}s)", flush=True)
    todo.sort(key=lambda k: SETS.index(k[0]))
    table = lambda name: pd.DataFrame([r for k in todo for r in done[k][name]])
    fair, rng, over = table("fair"), table("range"), table("overlay")
    daily = {(u, hr, n, *k): v for u, n, hr in todo for k, v in done[u, n, hr]["daily"].items()}

    OUT.mkdir(parents=True, exist_ok=True)
    key = ["set", "series", "model"]
    X.md(
        fair.drop(columns="asset").set_index(key),
        OUT / "fair_volatility",
        note="Registered target (squared returns), registered models plus fairer benchmarks.",
    )
    X.md(
        rng.drop(columns="asset").set_index(key),
        OUT / "range_volatility",
        note="Daily series except currencies, range-based variance as target and as HAR, analogue and GBM input.",
    )
    comp = comparisons(fair, "squared returns") + comparisons(rng, "range-based")
    X.md(
        pd.DataFrame(comp).set_index(["set", "target", "model", "vs"]),
        OUT / "comparisons",
        ".4g",
        "Paired comparisons of QLIKE (ratio < 1: the first model is better). Not pre-registered.",
    )
    X.md(
        pd.DataFrame(panel_dm(daily)).set_index(["set", "frequency", "model", "vs"]),
        OUT / "panel_dm",
        ".4g",
        "Diebold-Mariano on the cross-sectional mean loss of each day. Positive: the first model is better.",
    )
    X.md(
        over.set_index(["set", "asset"]),
        OUT / "overlay_matched",
        note="Volatility targeting vs constant positions matched on average exposure or volatility.",
    )
    X.md(
        pd.DataFrame(inference(over)).set_index(["set", "id"]),
        OUT / "inference",
        ".4g",
        "Registered endpoints with one value per asset. The equivalence margin is the smallest symmetric margin at which a 5% TOST would declare equivalence (H1: IC units; H7: FZ0 units; others: relative loss).",
    )


if __name__ == "__main__":
    main()
