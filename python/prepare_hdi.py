"""Reshape the UNDP Human Development file (one column per indicator and year) into one row per country and year,
and give each country its World Bank region and income group so the two sources line up."""
import re
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
hdi = pd.read_csv(ROOT / "data" / "raw" / "HDI.csv", encoding="latin1")
wb = pd.read_excel(ROOT / "data" / "raw" / "WorldBank.xlsx", "Development Indicators")

hdi = hdi[~hdi.iso3.str.startswith("ZZ")]          # drop the UNDP group and world totals
KEYS = {"hdi": "HDI", "le": "Life Expectancy", "eys": "Expected Schooling", "mys": "Mean Schooling", "gnipc": "GNI per Capita",
        "le_f": "Life Expectancy Female", "le_m": "Life Expectancy Male", "eys_f": "Expected Schooling Female",
        "eys_m": "Expected Schooling Male", "mys_f": "Mean Schooling Female", "mys_m": "Mean Schooling Male",
        "gni_pc_f": "GNI per Capita Female", "gni_pc_m": "GNI per Capita Male", "gii": "Gender Inequality Index",
        "pr_f": "Women in Parliament", "lfpr_f": "Labour Force Female", "lfpr_m": "Labour Force Male"}
parts = []
for k, name in KEYS.items():
    cols = [c for c in hdi.columns if re.fullmatch(k + r"_\d{4}", c)]
    m = hdi.melt(id_vars="iso3", value_vars=cols, var_name="v", value_name=name)
    m["Year"] = m.v.str[-4:].astype(int)
    parts.append(m.drop(columns="v").set_index(["iso3", "Year"]))
long = pd.concat(parts, axis=1).reset_index()

meta = wb.drop_duplicates("Country Code")[["Country Code", "Country Name", "Region", "IncomeGroup"]]
info = hdi[["iso3", "country", "hdicode"]].merge(meta, left_on="iso3", right_on="Country Code", how="left")
# Three countries are not in the World Bank file; all three are in East Asia & Pacific
info.loc[info.iso3.isin(["FSM", "LAO", "NRU"]), "Region"] = "East Asia & Pacific"
info["Country"] = info["Country Name"].fillna(info["country"])
info["HDI Group 2021"] = info.hdicode.fillna("Not ranked")
long = long.merge(info[["iso3", "Country", "Region", "IncomeGroup", "HDI Group 2021"]], on="iso3").rename(columns={"iso3": "Country Code"})
long["IncomeGroup"] = long["IncomeGroup"].fillna("Not classified")


def tier(v):
    if pd.isna(v):
        return None
    return "Very high" if v >= 0.8 else "High" if v >= 0.7 else "Medium" if v >= 0.55 else "Low"


long["HDI Tier"] = long["HDI"].map(tier)
long = long[["Country Code", "Country", "Region", "IncomeGroup", "HDI Group 2021", "Year", "HDI Tier"] + list(KEYS.values())]
long.to_csv(ROOT / "data" / "model" / "hdi_long.csv", index=False, encoding="utf-8")
print(long.shape, long.Year.min(), long.Year.max(), long["Country Code"].nunique())
