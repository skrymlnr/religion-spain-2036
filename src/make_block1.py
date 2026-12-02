import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
_os.chdir(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), ".."))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, pandas as pd
from spain_religion import *
df = load_spain()
dims = {"believing":"Believing (believes in God)","belonging":"Belonging (belongs to a denomination)","practice":"Practice (attends ≥ monthly)"}
allt = []
for v in dims:
    t = table(df, v); t["dimension"] = v; allt.append(t)
res = pd.concat(allt); res.to_csv("data/cohort_wave_shares.csv", index=False)
print(res[res.dimension=="practice"].pivot(index="cohort", columns="wave", values="p").round(2))
print(res[res.dimension=="practice"].pivot(index="cohort", columns="wave", values="n"))
fig, axs = plt.subplots(1, 3, figsize=(15, 4.6), sharey=True)
cmap = plt.get_cmap("viridis_r")
for ax, (v, title) in zip(axs, dims.items()):
    t = res[(res.dimension==v) & (res.n>=40)]
    for i, (c, g) in enumerate(t.groupby("cohort", observed=True)):
        ax.plot(g.wave, g.p*100, marker="o", ms=4, color=cmap(i/7), label=c)
        ax.fill_between(g.wave, g.lo*100, g.hi*100, color=cmap(i/7), alpha=.10)
    tot = table(df, v, by=["wave"]); ax.plot(tot.wave, tot.p*100, "k--", lw=2, label="All")
    ax.set_title(title, fontsize=10); ax.set_xticks([1981,1990,1999,2008,2017]); ax.grid(alpha=.3)
axs[0].set_ylabel("% (weighted)"); axs[2].legend(title="Birth cohort", fontsize=8, loc="upper right")
fig.suptitle("Spain: religion by birth cohort and wave (EVS Trend File; cells with n<40 hidden)")
plt.tight_layout(); plt.savefig("figures/fig1_cohort_wave.png", dpi=150)
