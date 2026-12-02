"""Block 1: believing / belonging / practice by birth cohort and wave. Spain, EVS Trend File 1981-2017 (ZA7503 v3.0.0)."""
import os
import numpy as np, pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

DTA = os.path.join(ROOT, "data", "raw", "ZA7503_v3-0-0.dta")
COLS = ["S003", "S020", "S017", "X002", "F024", "F028", "F050", "F063"]
COHORT_BINS = [1900, 1930, 1940, 1950, 1960, 1970, 1980, 1990, 2000]
COHORT_LABELS = ["<1930", "1930-39", "1940-49", "1950-59", "1960-69", "1970-79", "1980-89", "1990+"]

def load_spain():
    df = pd.read_stata(DTA, columns=COLS, convert_categoricals=False)
    df = df[df.S003 == 724].copy()
    # negative codes = missing (-1 don't know, -2 no answer, ...)
    for c in COLS[3:]:
        df.loc[df[c] < 0, c] = np.nan
    df = df.rename(columns={"S020": "wave", "S017": "w", "X002": "birth"})
    df["cohort"] = pd.cut(df.birth, bins=COHORT_BINS, labels=COHORT_LABELS, right=False)
    df["believing"] = np.where(df.F050.isna(), np.nan, (df.F050 == 1).astype(float))
    df["belonging"] = np.where(df.F024.isna(), np.nan, (df.F024 == 1).astype(float))
    df["practice"] = np.where(df.F028.isna(), np.nan, (df.F028 <= 3).astype(float))   # at least monthly
    df["god_imp_high"] = np.where(df.F063.isna(), np.nan, (df.F063 >= 8).astype(float))  # robustness: importance 8-10
    return df

def wshare(d, var):
    d = d.dropna(subset=[var, "w"])
    n = len(d)
    if n == 0: return pd.Series({"p": np.nan, "se": np.nan, "n": 0})
    w = d.w.values; y = d[var].values
    p = np.average(y, weights=w)
    neff = w.sum()**2 / (w**2).sum()          # Kish effective n
    se = np.sqrt(p*(1-p)/neff)
    return pd.Series({"p": p, "se": se, "n": n})

def table(df, var, by=("wave", "cohort")):
    t = df.groupby(list(by), observed=True).apply(lambda d: wshare(d, var), include_groups=False).reset_index()
    t["lo"] = (t.p - 1.96*t.se).clip(0, 1); t["hi"] = (t.p + 1.96*t.se).clip(0, 1)
    return t

if __name__ == "__main__":
    df = load_spain()
    print(df.groupby("wave").size())
    for v in ["believing", "belonging", "practice", "god_imp_high"]:
        print("\n==", v, "(total by wave)")
        print(table(df, v, by=["wave"]).round(3).to_string(index=False))
