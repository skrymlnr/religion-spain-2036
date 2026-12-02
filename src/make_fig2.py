import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
_os.chdir(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), ".."))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, pandas as pd, numpy as np
from spain_religion import load_spain
from forecast import wtotal, DIMS
df = load_spain(); fc = pd.read_csv("data/forecast_2036.csv"); bc = pd.read_csv("data/backcast_results.csv")
names = {"believing": "Believing (God)", "belonging": "Belonging (denomination)", "practice": "Practice (≥ monthly)"}
fig, axs = plt.subplots(1, 3, figsize=(15, 4.6))
for ax, v in zip(axs, DIMS):
    waves = [1981, 1990, 1999, 2008, 2017]
    ax.plot(waves, [wtotal(df, v, w)*100 for w in waves], "ko-", label="Observed (EVS)")
    f = fc[fc.dim == v]
    ff = pd.read_csv("data/forecast_2036_final.csv"); ff = ff[ff.dim == v]; ax.fill_between(ff.year, ff.final_lo*100, ff.final_hi*100, color="tab:blue", alpha=.12, label="FINAL range (A+B widened by back-cast error)")
    ax.fill_between(f.year, f.inf_lo*100, f.inf_hi*100, color="tab:blue", alpha=.28, label="Scenarios A+B + sampling (bootstrap)")
    ax.plot(f.year, f.B_central*100, color="tab:blue", lw=2, label="Central scenario B")
    ax.plot(f.year, f.A_continued_decline*100, color="tab:red", ls="--", lw=1, label="A: continued decline")
    ax.plot(f.year, f.C_slowdown*100, color="tab:green", ls="--", lw=1, label="C: slowdown")
    b = bc[bc.dim == v]
    ax.errorbar(b.target, b.B_central*100, yerr=[(b.B_central-b.lo)*100, (b.hi-b.B_central)*100], fmt="x", color="tab:orange", capsize=3, label="Back-cast (central + range)")
    ax.annotate(f"{f[f.year==2036].B_central.iloc[0]*100:.0f}%", (2036, f[f.year==2036].B_central.iloc[0]*100), textcoords="offset points", xytext=(-6, 8), fontsize=9)
    ax.set_title(names[v]); ax.set_xlim(1978, 2039); ax.set_ylim(0, 100); ax.grid(alpha=.3); ax.axvline(2017, color="gray", lw=.8, ls=":")
axs[0].set_ylabel("% of adults"); axs[2].legend(fontsize=7, loc="upper right")
fig.suptitle("Spain: forecast to 2036 with ranges, and back-casts of 2008 and 2017")
plt.tight_layout(); plt.savefig("figures/fig2_forecast.png", dpi=150)
