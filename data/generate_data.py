import csv
import random
from datetime import date

random.seed(7)

# WA employment by industry (thousands of persons) - modelled on ABS Labour Force data
# Base employment figures approximate real WA proportions as of 2019 Q1

industries = {
    "Mining":                        {"base": 115, "trend": 0.008,  "covid_shock": -0.05, "volatility": 0.03},
    "Construction":                  {"base": 130, "trend": 0.005,  "covid_shock": -0.10, "volatility": 0.04},
    "Health Care & Social Assistance":{"base": 155, "trend": 0.018, "covid_shock":  0.02, "volatility": 0.02},
    "Retail Trade":                  {"base": 140, "trend": 0.002,  "covid_shock": -0.15, "volatility": 0.03},
    "Professional Services":         {"base": 110, "trend": 0.012,  "covid_shock": -0.08, "volatility": 0.03},
    "Education & Training":          {"base": 100, "trend": 0.010,  "covid_shock": -0.03, "volatility": 0.02},
    "Accommodation & Food Services": {"base":  90, "trend": 0.004,  "covid_shock": -0.35, "volatility": 0.06},
    "Public Administration":         {"base":  75, "trend": 0.006,  "covid_shock":  0.05, "volatility": 0.02},
    "Manufacturing":                 {"base":  70, "trend": -0.003, "covid_shock": -0.08, "volatility": 0.03},
    "Transport & Warehousing":       {"base":  65, "trend": 0.007,  "covid_shock": -0.06, "volatility": 0.03},
    "Financial Services":            {"base":  55, "trend": 0.005,  "covid_shock": -0.04, "volatility": 0.02},
    "IT & Telecommunications":       {"base":  45, "trend": 0.020,  "covid_shock": -0.03, "volatility": 0.04},
    "Agriculture & Forestry":        {"base":  40, "trend": -0.002, "covid_shock": -0.02, "volatility": 0.05},
    "Arts & Recreation":             {"base":  30, "trend": 0.003,  "covid_shock": -0.40, "volatility": 0.07},
}

quarters = []
q = date(2019, 1, 1)
for _ in range(24):  # 2019 Q1 -> 2024 Q4
    quarters.append(q)
    m = q.month + 3
    y = q.year + (1 if m > 12 else 0)
    m = m if m <= 12 else m - 12
    q = date(y, m, 1)

rows = []
for industry, cfg in industries.items():
    emp = cfg["base"]
    for i, qdate in enumerate(quarters):
        is_covid = qdate.year == 2020 and qdate.month in (4, 7)
        is_recovery = qdate.year == 2020 and qdate.month == 10
        is_recovery2 = qdate.year == 2021 and qdate.month in (1, 4)

        if is_covid:
            emp *= (1 + cfg["covid_shock"])
        elif is_recovery:
            emp *= (1 - cfg["covid_shock"] * 0.5)
        elif is_recovery2:
            emp *= (1 - cfg["covid_shock"] * 0.3)
        else:
            emp *= (1 + cfg["trend"] / 4)

        emp += random.gauss(0, emp * cfg["volatility"] * 0.1)
        emp = max(emp, cfg["base"] * 0.4)

        rows.append({
            "quarter": qdate.strftime("%Y-Q") + str((qdate.month - 1) // 3 + 1),
            "date": qdate.isoformat(),
            "industry": industry,
            "employed_thousands": round(emp, 1),
            "year": qdate.year,
        })

with open("data/wa_employment.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print(f"Generated {len(rows)} rows across {len(industries)} industries and {len(quarters)} quarters")
