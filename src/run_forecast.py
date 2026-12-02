import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
_os.chdir(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), ".."))
import numpy as np, pandas as pd, json
from forecast import *
df = load_spain(); wpp = wpp_spain.load()
# ---------- back-casts ----------
bc = []
for var in DIMS:
    for maxw, tgt in [(1999, 2008), (2008, 2017)]:
        out, (est, al, be) = run(df, var, maxw, [tgt], wpp)
        obs = wtotal(df, var, tgt)
        pooled = np.concatenate([np.array(out[tgt][s][1:]) for s in SCEN])
        lo, hi = np.percentile(pooled, [2.5, 97.5])
        # baselines
        waves = [w for w in sorted(df.wave.unique()) if w <= maxw]
        tot = np.array([wtotal(df, var, w) for w in waves])
        naive = tot[-1]
        lin = np.polyval(np.polyfit(waves, tot, 1), tgt)
        row = dict(dim=var, train=f"1981-{maxw}", target=tgt, observed=obs, lo=lo, hi=hi,
                   inside=bool(lo <= obs <= hi), naive_last=naive, naive_linear=lin, period_slope_beta=be)
        for s in SCEN: row[s] = out[tgt][s][0]
        row["err_central"] = row["B_central"] - obs
        row["err_naive_last"] = naive - obs; row["err_naive_linear"] = lin - obs
        bc.append(row)
bc = pd.DataFrame(bc); bc.to_csv("data/backcast_results.csv", index=False)
pd.set_option("display.width", 250)
print((bc.set_index(["dim", "target"])[["observed", "lo", "hi", "inside", "A_continued_decline", "B_central", "C_slowdown", "naive_last", "naive_linear"]]*1).round(3).to_string())
print("\nMean abs error, pp (central scenario / naive-last / naive-linear):")
for t, g in bc.groupby("target"):
    print(t, round(g.err_central.abs().mean()*100, 1), round(g.err_naive_last.abs().mean()*100, 1), round(g.err_naive_linear.abs().mean()*100, 1))
print("overall", round(bc.err_central.abs().mean()*100,1), round(bc.err_naive_last.abs().mean()*100,1), round(bc.err_naive_linear.abs().mean()*100,1))
# ---------- forecast ----------
years = [2017, 2022, 2027, 2032, 2036]
rows = []
for var in DIMS:
    out, (est, al, be) = run(df, var, 2017, years, wpp)
    print(var, "beta/yr", round(be, 4), "est cohorts", est)
    for T in years:
        pooled = np.concatenate([np.array(out[T][s][1:]) for s in SCEN])
        inf = np.concatenate([np.array(out[T][s][1:]) for s in ['A_continued_decline','B_central']])
        r = dict(dim=var, year=T, inf_lo=np.percentile(inf,2.5), inf_mid=np.median(inf), inf_hi=np.percentile(inf,97.5), lo=np.percentile(pooled, 2.5), mid=np.median(pooled), hi=np.percentile(pooled, 97.5))
        for s in SCEN:
            arr = np.array(out[T][s][1:]); r[s] = out[T][s][0]; r[s+"_lo"] = np.percentile(arr, 2.5); r[s+"_hi"] = np.percentile(arr, 97.5)
        rows.append(r)
fc = pd.DataFrame(rows); fc.to_csv("data/forecast_2036.csv", index=False)
print(fc[fc.year.isin([2017, 2036])].round(3).to_string())
