# Religion in Spain, 2036: believing, belonging, practice

Homework "Religion in Europe, 2036" (individual). Country: **Spain**. Data: EVS/WVS Integrated Trend File 1981-2017 (GESIS, ZA7503 v3.0.0), five Spanish waves (1981, 1990, 1999, 2008, 2017); UN World Population Prospects 2024 (medium variant) for the population structure.

## Result in one table (share of adults)

| | 2017 (observed) | 2036 central | 2036 final range |
|---|---|---|---|
| Believing (believes in God) | 68% | 55% | 38-68% |
| Belonging (belongs to a denomination) | 63% | 46% | 32-57% |
| Practice (attends services at least monthly) | 23% | 14% | 5-22% |

The direction (decline in all three) is robust; the exact numbers are not. See `scenario_2036.md` for the one-page reader version and the notebook for the full analysis.

## Self-test (back-cast) in short

Predicting waves 2008 and 2017 from earlier data: mean absolute error 4.6 percentage points for the model, versus 8.4 for "last wave carried forward" and 5.4 for a linear trend. But the observed value fell inside the model's original range in only 1 of 6 cases, so the ranges were too narrow; the final ranges were widened by the typical back-cast error. Errors for belief and belonging were mostly one-sided (model too optimistic). Details in the notebook (section 5-6).

## Files

| Path | What |
|---|---|
| `notebook.ipynb` | The whole system, step by step, with outputs |
| `scenario_2036.md` | One-page scenario for a general reader |
| `MY_FORECAST.md` | My own forecast, written by me after the analysis (last commit) |
| `AI_LOG.md` | AI-use log |
| `src/` | Code: `spain_religion.py` (data, cohort shares), `wpp_spain.py` (UN population), `forecast.py` (model), `run_forecast.py` (back-casts + forecast + bootstrap), `finalize.py` (range widening), `make_block1.py`, `make_fig2.py` (figures) |
| `data/` | Derived result tables (CSV). `data/raw/` is for the raw files, which are **not** committed |
| `figures/` | `fig1_cohort_wave.png`, `fig2_forecast.png` |

## How to reproduce

1. Register for free at GESIS, download `ZA7503_v3-0-0.dta.zip` (EVS Trend File 1981-2017), unzip, and put `ZA7503_v3-0-0.dta` into `data/raw/`.
2. Download from the UN WPP site (Downloads, Standard Projections) the file `WPP2024_POP_F01_1_POPULATION_SINGLE_AGE_BOTH_SEXES.xlsx` and put it into `data/raw/`.
3. `pip install -r requirements.txt`
4. Open `notebook.ipynb` and run all cells (about 2-3 minutes), or run `python src/run_forecast.py`, `python src/finalize.py`, `python src/make_fig2.py` from the repository root.

## Method in five lines

1. Three indicators: `F050` (believes in God), `F024` (belongs to a denomination), `F028` codes 1-3 (attends at least monthly); `F063` as a robustness check. Weights `S017`, birth year `X002`. Variable codes were checked against the GESIS codebook.
2. Shares by birth-decade cohort and wave, with weighted 95% intervals.
3. Model per dimension: `logit P = cohort effect + beta x (year - 1981)`; new cohorts (born 2000-2018) extrapolated from the step between the last estimated cohorts; jump-off corrected to the last observed wave; weighted by the UN adult population by cohort.
4. Three scenarios fixed in advance (A continued decline, B central, C slowdown) plus 300 bootstrap draws.
5. Final range = scenarios A+B with bootstrap, widened by the RMSE of the back-casts scaled by the square root of 19/9.

## Limitations

* Age, period and cohort effects cannot be separated; the time slope mixes age and period.
* Cohorts born 2000-2018 (about 24% of adults in 2036) are extrapolated, not observed.
* Scenario multipliers are judgement, not estimates; dropping scenario C from the final range rests on only 6 comparisons.
* The widening rests on two back-casts; the "6 of 6" coverage after widening is in-sample.
* The jump-off correction was added after seeing the first back-cast and did not lower the average error (4.1 before, 4.6 after); it is kept because the forecast should start from the observed level.
* An early version applied the slope damping of scenarios B and C to the whole period instead of only the future; this was found and fixed before the final results.
* No shocks (migration, Church, politics) are modelled.

## AI use

Code and drafts were produced with AI assistance; see `AI_LOG.md`. `MY_FORECAST.md` is written by me.
