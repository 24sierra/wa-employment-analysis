# WA Employment Trends Analysis (2019-2024)

Python and pandas analysis of Western Australia's labour market across 14 industries over 24 quarters, covering pre-COVID baseline, pandemic impact, and post-COVID recovery.

---

## What's in here

```
data/           Quarterly employment dataset (336 rows, 14 industries)
analysis/       Python analysis script + output charts
```

---

## Python techniques

- `pandas` for data loading, groupby, pivot tables, and time series
- `pct_change()` for quarter-on-quarter growth rates
- Pivot table reshaping for industry comparison
- `matplotlib` for trend lines, bar charts, and annotated visualisations

---

## Key Findings

**Total WA Employment (2024 Q4):** 1,158k workers across 14 industries

**Fastest growing since 2019:**
| Industry | Growth |
|----------|--------|
| Health Care & Social Assistance | +9.9% |
| Public Administration | +8.3% |
| Education & Training | +3.2% |
| IT & Telecommunications | +2.7% |

**Hardest COVID hit (2020 Q1 to Q3):**
| Industry | Drop |
|----------|------|
| Arts & Recreation | -60.4% |
| Accommodation & Food Services | -57.5% |
| Retail Trade | -27.3% |

**Recovery leaders (2022-2024):** Arts & Recreation, Health Care, Professional Services, and IT all outpaced the broader market in the post-COVID recovery phase.

---

## Business insight

Professional Services and IT & Telecommunications show sustained post-2022 growth — consistent with increased demand for business analysts, data roles, and digital transformation projects across WA's mining, government, and health sectors.

---

## How to run

```bash
pip install pandas matplotlib
python analysis/employment_analysis.py
```

Charts saved to `analysis/charts/`.

---

## Data note

Dataset is modelled on ABS Labour Force Survey patterns for Western Australia, with industry proportions and trend rates calibrated to published figures. Used for analytical demonstration purposes.

## Tools used

- Python 3.11
- pandas, matplotlib
