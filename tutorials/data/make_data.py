"""Generate the simulated, deliberately messy clinical data used in the
data-wrangling tutorials (5a and 5b).

These data are SIMULATED. They describe no real people. Run with:
    uv run python tutorials/data/make_data.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

rng = np.random.default_rng(5150)
out = Path(__file__).parent / "raw"
out.mkdir(exist_ok=True)

n = 60
ids = [f"S{i:03d}" for i in range(1, n + 1)]

# --- subjects.csv: one row per subject, with inconsistent labels ---------------
is_drug = np.array([True] * 30 + [False] * 30)
rng.shuffle(is_drug)
is_female = rng.random(n) < 0.5

sex_variants = {True: ["F", "female", "Female"], False: ["M", "male", "Male"]}
grp_variants = {True: ["drug", "Drug", "DRUG"], False: ["placebo", "Placebo", "PLACEBO"]}
sex = [rng.choice(sex_variants[bool(f)]) for f in is_female]
group = [rng.choice(grp_variants[bool(d)]) for d in is_drug]

age = rng.integers(18, 66, size=n).astype(float)
age[[4, 17, 40]] = np.nan          # missing ages
age[22] = 999                      # an impossible value (a data-entry code)

site = rng.choice(["Scranton", "Philadelphia", "Pittsburgh"], size=n)

start = pd.Timestamp("2026-01-05")
enrolled = [(start + pd.Timedelta(days=int(d))).strftime("%Y-%m-%d")
            for d in rng.integers(0, 85, size=n)]
enrolled[10] = ""                  # a missing date
enrolled[33] = ""

subjects = pd.DataFrame({
    "Subject ID": ids,
    "Sex": sex,
    "Age": age,
    "Treatment Group": group,
    "Site": site,
    "Enrolled": enrolled,
})
subjects["Age"] = subjects["Age"].astype("Int64")   # whole numbers, blank when missing
subjects.to_csv(out / "subjects.csv", index=False)

# --- bp_wide.csv: wide format, -99 for missing, a duplicate row, id mismatches --
keep = [i for i in ids if i not in ("S007", "S031", "S052")]   # no BP for these
keep_drug = {i: d for i, d in zip(ids, is_drug)}
rows = []
for sid in keep:
    base = rng.normal(135, 12)
    d = keep_drug[sid]
    w0 = base
    w4 = base - (8 if d else 1) + rng.normal(0, 6)
    w8 = base - (14 if d else 2) + rng.normal(0, 6)
    rows.append([sid, round(w0), round(w4), round(w8)])
for sid in ("S061", "S062"):                                    # not in subjects.csv
    base = rng.normal(135, 12)
    rows.append([sid, round(base), round(base - 3), round(base - 5)])

bp = pd.DataFrame(rows, columns=["Subject ID", "sbp_week0", "sbp_week4", "sbp_week8"])
# sprinkle in missing values coded as -99
for r, c in [(3, "sbp_week4"), (9, "sbp_week8"), (14, "sbp_week4"), (20, "sbp_week8"),
             (27, "sbp_week4"), (33, "sbp_week8"), (41, "sbp_week8"), (48, "sbp_week4")]:
    bp.loc[r, c] = -99
bp = pd.concat([bp, bp.iloc[[14]]], ignore_index=True)           # a duplicated row
bp.to_csv(out / "bp_wide.csv", index=False)

print(subjects.shape, bp.shape)
