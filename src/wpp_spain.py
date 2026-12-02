"""Spain population by single age (UN WPP 2024, medium variant) -> adult cohort shares for a given year."""
import os
import pandas as pd
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
F = os.path.join(ROOT, "data", "raw", "WPP2024_POP_F01_1_POPULATION_SINGLE_AGE_BOTH_SEXES.xlsx")
def load():
    out = []
    for sh in ["Estimates", "Medium variant"]:
        raw = pd.read_excel(F, sheet_name=sh, header=None, nrows=30)
        hr = raw.index[raw.apply(lambda r: r.astype(str).str.contains("Region, subregion").any(), axis=1)][0]
        d = pd.read_excel(F, sheet_name=sh, header=hr)
        d = d[d["Region, subregion, country or area *"] == "Spain"]
        out.append(d)
    d = pd.concat(out)
    ages = [c for c in d.columns if isinstance(c, (int, float)) or c == "100+"]
    d = d[["Year"] + ages].set_index("Year"); d.columns = [100 if c == "100+" else int(c) for c in d.columns]
    return d * 1000   # thousands -> persons
def age_by_year(d, year): return d.loc[year]
if __name__ == "__main__":
    d = load()
    for y in (2017, 2036): print(y, round(d.loc[y].sum()/1e6, 2), "mln total;", round(d.loc[y, 18:].sum()/1e6, 2), "mln aged 18+")
    d.to_csv("data/wpp2024_spain_single_age.csv")
