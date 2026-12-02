"""Block 2: cohort-replacement forecast of believing / belonging / practice (Spain, to 2036) + back-casts.

Model (per dimension):  logit P(y=1) = alpha_cohort + beta * (year - 1981)
  - alpha_cohort: one effect per birth-decade cohort (estimated if the cohort has >= MINN respondents in the training data)
  - beta: common period slope (absorbs age + period effects; APC cannot be separated)
  - younger cohorts without enough data: alpha extrapolated from the last estimated cohorts' decade-to-decade step
Population weights: UN WPP 2024 (adults 18+ by birth cohort).
"""
import numpy as np, pandas as pd
from spain_religion import load_spain
import wpp_spain

EDG = [1800, 1930, 1940, 1950, 1960, 1970, 1980, 1990, 2000, 2010, 2019]
LAB = ["<1930", "1930s", "1940s", "1950s", "1960s", "1970s", "1980s", "1990s", "2000s", "2010s"]
MINN = 100
# scenario = (multiplier on period slope beta, multiplier on decade step of new cohorts) -- fixed a priori, NOT tuned
SCEN = {"A_continued_decline": (1.00, 1.00), "B_central": (0.75, 0.50), "C_slowdown": (0.50, 0.00)}
DIMS = ["believing", "belonging", "practice"]
expit = lambda x: 1/(1+np.exp(-x))

def logit_fit(X, y, w, iters=50):
    b = np.zeros(X.shape[1])
    for _ in range(iters):
        p = expit(X@b); W = w*p*(1-p) + 1e-9
        H = X.T@(X*W[:, None]) + 1e-6*np.eye(X.shape[1])
        step = np.linalg.solve(H, X.T@(w*(y-p)))
        b += step
        if np.abs(step).max() < 1e-8: break
    return b

def prep(df, var, maxwave):
    d = df[df.wave <= maxwave].dropna(subset=[var, "birth", "w"]).copy()
    d["c"] = pd.cut(d.birth, EDG, labels=LAB, right=False)
    return d[["wave", "c", "w", var]].rename(columns={var: "y"})

def fit(d):
    n = d.groupby("c", observed=True).size()
    est = [c for c in LAB if n.get(c, 0) >= MINN]
    dd = d[d.c.isin(est)]
    X = np.column_stack([(dd.c == c).astype(float).values for c in est] + [(dd.wave - 1981).values.astype(float)])
    b = logit_fit(X, dd.y.values.astype(float), dd.w.values)
    return est, b[:-1], b[-1]

def cohort_alphas(est, alpha, mult_step):
    a = dict(zip(est, alpha)); k = LAB.index(est[-1])
    step = min(np.mean(np.diff(alpha[-4:])), 0.0) if len(alpha) >= 2 else 0.0
    for j in range(k+1, len(LAB)):
        a[LAB[j]] = a[est[-1]] + (j-k)*step*mult_step
    return a

def pop_shares(year, wpp):
    s = wpp.loc[float(year)]; s = s[s.index >= 18]
    birth = year - s.index
    c = pd.cut(birth, EDG, labels=LAB, right=False)
    return (s.groupby(c, observed=True).sum()/s.sum()).reindex(LAB).fillna(0.0)

def predict(est, alpha, beta, T, shares, scen, tlast, delta=0.0):
    mb, ms = SCEN[scen]
    a = cohort_alphas(est, alpha, ms)
    return sum(shares[c]*expit(a[c] + delta + beta*(min(T, tlast)-1981) + mb*beta*max(T-tlast, 0)) for c in LAB if shares[c] > 0)

def jump_off(est, alpha, beta, shares_tl, scen, tlast, obs_tl):
    """Jump-off correction: constant logit shift so the model reproduces the OBSERVED total in the last training wave."""
    lo, hi = -2.0, 2.0
    for _ in range(60):
        mid = (lo+hi)/2
        if predict(est, alpha, beta, tlast, shares_tl, scen, tlast, mid) < obs_tl: lo = mid
        else: hi = mid
    return (lo+hi)/2

def run(df, var, maxwave, targets, wpp, B=300, seed=1):
    """Fit on waves<=maxwave; return {T: {scen: (point, boot array)}} for each target year."""
    rng = np.random.default_rng(seed)
    d = prep(df, var, maxwave)
    sh = {T: pop_shares(T, wpp) for T in targets}; sh_tl = pop_shares(maxwave, wpp)
    obs = lambda dd: np.average(dd[dd.wave == maxwave].y, weights=dd[dd.wave == maxwave].w)
    est, al, be = fit(d)
    dl = {s: jump_off(est, al, be, sh_tl, s, maxwave, obs(d)) for s in SCEN}
    out = {T: {s: [predict(est, al, be, T, sh[T], s, maxwave, dl[s])] for s in SCEN} for T in targets}
    groups = [g for _, g in d.groupby("wave")]
    for _ in range(B):
        bs = pd.concat([g.sample(len(g), replace=True, random_state=int(rng.integers(1e9))) for g in groups])
        try: e, a, b = fit(bs)
        except Exception: continue
        for s in SCEN:
            dls = jump_off(e, a, b, sh_tl, s, maxwave, obs(bs))
            for T in targets: out[T][s].append(predict(e, a, b, T, sh[T], s, maxwave, dls))
    return out, (est, al, be)

def wtotal(df, var, wave):
    d = df[(df.wave == wave)].dropna(subset=[var, "w"])
    return np.average(d[var], weights=d.w)
