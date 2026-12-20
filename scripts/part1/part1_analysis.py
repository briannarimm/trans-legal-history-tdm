"""part1_analysis: phase 4 and phase 6 statistics for Part 1 (local machine only).

Input is master_counts.csv (long format; see docs/part1/data-dictionary.md):
institution, year, item (label_id or marker_id), kind (label|marker),
docs_with_use, uses, total_docs.

Functions
- shares(): share of each label among label uses, by institution and year.
- crossover(): first year label A leads label B and keeps the lead for k years.
- midpoint(): logistic fit of a share series, with a bootstrap 95% interval.
- toda_yamamoto(): Granger-type test for series with trends.
- break_year(): best single break year for the lead-lag direction (H5).
- wilson(): Wilson 95% interval for a proportion (precision).
- decision(): the precision decision rule of the protocol.
"""
from __future__ import annotations

import math
import warnings

import numpy as np
import pandas as pd

# ---------------------------------------------------------------- shares


def shares(master: pd.DataFrame, labels_in_denominator: list[str], min_uses: int = 0) -> pd.DataFrame:
    """Share = documents with label / sum of documents with any denominator label (same institution, year).

    The protocol uses document counts (a document counts once per label).
    """
    d = master[(master["kind"] == "label") & (master["item"].isin(labels_in_denominator))]
    tot = d.groupby(["institution", "year"])["docs_with_use"].sum().rename("label_docs_total")
    d = d.join(tot, on=["institution", "year"])
    d["share"] = d["docs_with_use"] / d["label_docs_total"].where(d["label_docs_total"] > 0)
    d["is_sparse"] = d["label_docs_total"] < max(min_uses, 1)
    return d[["institution", "year", "item", "docs_with_use", "label_docs_total", "share", "is_sparse"]]


def five_year(df: pd.DataFrame) -> pd.DataFrame:
    """Pool a share table into 5-year periods (for sparse series)."""
    d = df.copy()
    d["period"] = (d["year"] // 5) * 5
    g = d.groupby(["institution", "period", "item"], as_index=False)[["docs_with_use"]].sum()
    tot = g.groupby(["institution", "period"])["docs_with_use"].transform("sum")
    g["share"] = g["docs_with_use"] / tot
    return g


# ---------------------------------------------------------------- crossover


def crossover(share_wide: pd.DataFrame, a: str, b: str, hold: int = 3):
    """share_wide: index = year, columns = items. First year a > b that holds for `hold` years."""
    s = share_wide[[a, b]].dropna().sort_index()
    lead = (s[a] > s[b]).astype(int).to_numpy()
    years = s.index.to_numpy()
    for i in range(len(lead) - hold + 1):
        if lead[i:i + hold].all() and (i == 0 or not lead[i - 1]):
            return int(years[i])
    return None


# ---------------------------------------------------------------- midpoint


def _logistic(t, k, r, t0):
    return k / (1 + np.exp(-r * (t - t0)))


def midpoint(years, docs, totals, n_boot: int = 2000, seed: int = 20261216, min_years: int = 15):
    """Fit share(t) = K / (1 + exp(-r (t - t0))). Return t0, K, r and a bootstrap 95% interval for t0.

    Bootstrap: resample years with their counts (case resampling), refit.
    """
    from scipy.optimize import curve_fit

    years = np.asarray(years, float)
    docs = np.asarray(docs, float)
    totals = np.asarray(totals, float)
    ok = totals > 0
    years, docs, totals = years[ok], docs[ok], totals[ok]
    if len(years) < min_years:
        return {"t0": None, "lo": None, "hi": None, "K": None, "r": None, "n_years": len(years),
                "note": f"fewer than {min_years} years: not fitted"}
    y = docs / totals

    def fit(t, yy, w):
        p0 = [max(yy.max(), 0.05), 0.3, t[np.argmin(np.abs(yy - yy.max() / 2))]]
        bounds = ([0, 0.001, t.min() - 30], [1.0, 5.0, t.max() + 30])
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            p, _ = curve_fit(_logistic, t, yy, p0=p0, bounds=bounds, sigma=1 / np.sqrt(w), maxfev=20000)
        return p

    p = fit(years, y, totals)
    rng = np.random.default_rng(seed)
    boots = []
    for _ in range(n_boot):
        idx = rng.integers(0, len(years), len(years))
        try:
            boots.append(fit(years[idx], y[idx], totals[idx])[2])
        except Exception:
            pass
    lo, hi = (np.percentile(boots, [2.5, 97.5]) if len(boots) > n_boot * 0.8 else (None, None))
    return {"t0": float(p[2]), "lo": None if lo is None else float(lo), "hi": None if hi is None else float(hi),
            "K": float(p[0]), "r": float(p[1]), "n_years": len(years), "n_boot_ok": len(boots),
            "boot": np.asarray(boots)}


def lag_interval(boot_law, boot_press, seed: int = 20261216):
    """95% interval of (law midpoint - press midpoint) from two independent bootstrap samples."""
    rng = np.random.default_rng(seed)
    n = min(len(boot_law), len(boot_press))
    if n == 0:
        return (None, None)
    d = rng.choice(boot_law, n) - rng.choice(boot_press, n)
    lo, hi = np.percentile(d, [2.5, 97.5])
    return (float(lo), float(hi))


# ---------------------------------------------------------------- lead-lag


def integration_order(x, max_d: int = 2, alpha: float = 0.05) -> int:
    """Order of integration from ADF (unit root) and KPSS (stationarity). Takes the larger of the two."""
    from statsmodels.tsa.stattools import adfuller, kpss

    x = pd.Series(x).dropna().to_numpy()
    for d in range(max_d + 1):
        z = np.diff(x, n=d) if d else x
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            adf_p = adfuller(z, autolag="AIC")[1]
            kpss_p = kpss(z, regression="c", nlags="auto")[1]
        if adf_p < alpha and kpss_p > alpha:
            return d
    return max_d


def toda_yamamoto(df: pd.DataFrame, cause: str, effect: str, p: int, d_max: int | None = None) -> dict:
    """Does `cause` help to predict `effect`? VAR(p + d_max) in levels; Wald test on the first p lags of cause.

    df: index = year (no gaps), columns include cause and effect (shares).
    """
    from statsmodels.tsa.api import VAR

    data = df[[effect, cause]].dropna().reset_index(drop=True)
    if d_max is None:
        d_max = max(integration_order(data[effect]), integration_order(data[cause]))
    k = p + d_max
    if len(data) < 3 * k + 5:
        return {"cause": cause, "effect": effect, "p": p, "d_max": d_max, "n": len(data),
                "stat": None, "pvalue": None, "note": "too few years"}
    res = VAR(data).fit(k, trend="c")
    # coefficient names: L{lag}.{cause} in the equation of effect
    names = [f"L{i}.{cause}" for i in range(1, p + 1)]
    params = res.params[effect]
    cov = res.cov_params()
    idx = [f"{n}" for n in names]
    b = params.loc[idx].to_numpy()
    rows = [(n, effect) for n in idx]
    V = cov.loc[rows, rows].to_numpy()
    stat = float(b @ np.linalg.pinv(V) @ b)
    from scipy.stats import chi2

    return {"cause": cause, "effect": effect, "p": p, "d_max": d_max, "n": len(data),
            "stat": stat, "pvalue": float(chi2.sf(stat, p))}


def lead_lag_table(df: pd.DataFrame, pairs: list[tuple[str, str]], lags=(1, 2, 3)) -> pd.DataFrame:
    """All pairs, both directions, all lag lengths (the protocol reports all of them)."""
    out = []
    for a, b in pairs:
        for cause, effect in [(a, b), (b, a)]:
            for p in lags:
                out.append(toda_yamamoto(df, cause, effect, p))
    return pd.DataFrame(out)


def break_year(df: pd.DataFrame, press: str, law: str, years=range(2005, 2021), p: int = 1) -> pd.DataFrame:
    """For each candidate break year: lead-lag before and after, and the fit of a model with a break.

    The best break year is the one with the smallest residual sum of squares of the law equation with
    separate coefficients before and after (a simple Quandt-Andrews-type search). Report it as estimated.
    """
    import statsmodels.api as sm

    d = df[[law, press]].dropna().copy()
    rows = []
    for by in years:
        y = d[law].iloc[p:]
        X = pd.concat({f"law_l{i}": d[law].shift(i) for i in range(1, p + 1)} |
                      {f"press_l{i}": d[press].shift(i) for i in range(1, p + 1)}, axis=1).iloc[p:]
        post = (y.index >= by).astype(int)
        Xb = X.copy()
        for c in X.columns:
            Xb[c + "_post"] = X[c] * post
        Xb["post"] = post
        Xb = sm.add_constant(Xb)
        try:
            m = sm.OLS(y, Xb).fit()
        except Exception:
            continue
        rows.append({"break_year": by, "ssr": m.ssr, "n_pre": int((post == 0).sum()), "n_post": int(post.sum()),
                     "press_effect_pre": float(m.params.filter(regex=r"^press_l\d+$").sum()),
                     "press_effect_post_change": float(m.params.filter(regex=r"^press_l\d+_post$").sum())})
    t = pd.DataFrame(rows)
    if len(t):
        t["best"] = t["ssr"] == t["ssr"].min()
    return t


# ---------------------------------------------------------------- validation


def wilson(k: int, n: int, z: float = 1.959964):
    if n == 0:
        return (None, None, None)
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (p, max(0.0, c - h), min(1.0, c + h))


def decision(precision: float) -> str:
    if precision is None:
        return "no sample"
    if precision >= 0.90:
        return "use"
    if precision >= 0.75:
        return "use with caveat"
    return "change or drop"


def precision_table(codes: pd.DataFrame) -> pd.DataFrame:
    """codes: columns corpus, label_or_marker, code (1/0). Returns precision, Wilson interval, decision."""
    g = codes.groupby(["corpus", "label_or_marker"])["code"].agg(["sum", "count"]).reset_index()
    vals = [wilson(int(s), int(n)) for s, n in zip(g["sum"], g["count"])]
    g["precision"] = [v[0] for v in vals]
    g["lo"] = [v[1] for v in vals]
    g["hi"] = [v[2] for v in vals]
    g["decision"] = [decision(p) for p in g["precision"]]
    return g
