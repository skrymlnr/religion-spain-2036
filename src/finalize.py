"""Widen forecast ranges by the empirical size of our own back-cast mistakes (RMSE per dimension, central scenario B),
scaled to the forecast horizon with sqrt(h/9) (the back-casts looked 9 years ahead)."""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
_os.chdir(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), ".."))

import numpy as np, pandas as pd
fc = pd.read_csv("data/forecast_2036.csv"); bc = pd.read_csv("data/backcast_results.csv")
rmse = bc.groupby("dim").err_central.apply(lambda e: np.sqrt((e**2).mean()))
bias = bc.groupby("dim").err_central.mean()
print("RMSE (pp):", (rmse*100).round(1).to_dict(), "| mean signed error (pp):", (bias*100).round(1).to_dict())
fc["h"] = fc.year - 2017
fc["margin"] = [rmse[d]*np.sqrt(max(h, 0)/9) for d, h in zip(fc.dim, fc.h)]
fc["final_lo"] = (fc.inf_lo - fc.margin).clip(0, 1); fc["final_hi"] = (fc.inf_hi + fc.margin).clip(0, 1)
fc.to_csv("data/forecast_2036_final.csv", index=False)
print(fc[fc.year == 2036][["dim", "B_central", "inf_lo", "inf_hi", "margin", "final_lo", "final_hi"]].round(3).to_string(index=False))
# sanity (in-sample, therefore optimistic): would the back-cast ranges, widened by the same RMSE (h=9, factor 1), have covered the observed value?
cov = ((bc.observed >= bc.lo - bc.dim.map(rmse)) & (bc.observed <= bc.hi + bc.dim.map(rmse)))
print("back-cast coverage after widening (in-sample):", int(cov.sum()), "of", len(bc))
