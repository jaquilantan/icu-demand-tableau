"""Recalculate every number in the Tableau workbook and the report from the source CSVs.

Usage: python scripts/recalculate.py [folder with the MIMIC-III demo CSVs]     default: data/
Writes one CSV per chart to results/ (totals only, no patient rows).
"""
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "data"
OUT = ROOT / "results"
OUT.mkdir(exist_ok=True)

rx = pd.read_csv(DATA / "PRESCRIPTIONS.csv")
icu = pd.read_csv(DATA / "ICUSTAYS.csv")
proc = pd.read_csv(DATA / "PROCEDURES_ICD.csv")

# 1. Route of administration
routes = rx["route"].value_counts().rename_axis("route").reset_index(name="prescriptions")
routes["share_of_all"] = (routes["prescriptions"] / len(rx)).round(4)
top10 = routes.head(10)["prescriptions"].sum()
routes["share_of_top_10_routes"] = (routes["prescriptions"] / top10).where(routes.index < 10).round(4)
routes.to_csv(OUT / "1_routes.csv", index=False)

# 2. Most prescribed drugs
drugs = rx["drug"].value_counts().head(15).rename_axis("drug").reset_index(name="prescriptions")
drugs["share_of_top_15"] = (drugs["prescriptions"] / drugs["prescriptions"].sum()).round(4)
drugs.to_csv(OUT / "2_top_15_drugs.csv", index=False)

# 3. Ventilation (ICD-9 procedure codes; 9671 officially means under 96 hours)
names = {9604: "Endotracheal intubation", 9671: "Ventilation, under 96 hours",
         9672: "Ventilation, 96 hours or more", 9605: "Other intubation"}
vent = proc["icd9_code"].map(names).dropna().value_counts().rename_axis("procedure").reset_index(name="count")
vent.to_csv(OUT / "3_ventilation.csv", index=False)

# 4. ICU length of stay
los = icu["los"]
long = los >= 10
summary = pd.Series({
    "stays": len(los), "median_days": round(los.median(), 2), "mean_days": round(los.mean(), 2),
    "longest_days": round(los.max(), 2), "stays_10_days_or_more": int(long.sum()),
    "share_of_stays_10_days_or_more": round(long.mean(), 4),
    "share_of_icu_days_from_those_stays": round(los[long].sum() / los.sum(), 4)})
summary.rename_axis("measure").reset_index(name="value").to_csv(OUT / "4_length_of_stay.csv", index=False)

# 5. Length of stay by first care unit
units = icu.groupby("first_careunit")["los"].agg(stays="count", median_days="median", longest_days="max").round(2)
units.sort_values("stays", ascending=False).to_csv(OUT / "5_length_of_stay_by_unit.csv")

print(f"{len(rx):,} prescriptions, {rx['route'].nunique()} routes")
print(f"IV: {routes.loc[0, 'share_of_all']:.1%} of all prescriptions, "
      f"{routes.loc[0, 'share_of_top_10_routes']:.2%} of the ten most used routes")
print(summary.to_string())
print("saved to", OUT)
