"""Recalculate the figures written on the report pages and in the README straight from the source files,
and stop with a list of every figure that does not match.

Run prepare_hdi.py first so data/model/hdi_long.csv exists."""
from pathlib import Path
import sys
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
wb = pd.read_excel(ROOT / "data" / "raw" / "WorldBank.xlsx", "Development Indicators")
hd = pd.read_csv(ROOT / "data" / "model" / "hdi_long.csv")

GDP, GDPPC = "GDP (USD)", "GDP per capita (USD)"
LE, IMR = "Life expectancy at birth (years)", "Infant mortality rate (per 1,000 live births)"
NET, KWH = "Individuals using the Internet (% of population)", "Electric power consumption (kWh per capita)"
UNEMP, BIRTH, DEATH = "Unemployment (% of total labor force) (modeled ILO estimate)", "Birth rate, crude (per 1,000 people)", "Death rate, crude (per 1,000 people)"
wb["Population"] = wb[GDP] / wb[GDPPC]
wb.loc[wb[KWH] <= 0, KWH] = None          # zeros are missing values, as in the report

results = []


def check(label, got, expected, places):
    ok = round(got, places) == expected
    results.append((ok, label, round(got, places), expected))


def year(df, col):
    return df[df.Year == 0] if False else df


def avg(col, y, **f):
    d = wb[(wb.Year == y)]
    for k, v in f.items():
        d = d[d[k] == v]
    return d[col].mean()


# Executive Overview
g18 = wb[wb.Year == 2018]
world18 = g18[GDP].sum()
check("World GDP 2018, $ trillion", world18 / 1e12, 83.9, 1)
check("World GDP 1990, $ trillion", wb[wb.Year == 1990][GDP].sum() / 1e12, 22.5, 1)
top10 = g18.nlargest(10, GDP)
check("Top ten economies share of GDP, %", top10[GDP].sum() / world18 * 100, 68.0, 1)
usch = g18[g18["Country Name"].isin(["United States", "China"])][GDP].sum()
check("United States and China share, %", usch / world18 * 100, 40.7, 1)
reg = g18.groupby("Region")[GDP].sum() / world18 * 100
check("East Asia & Pacific share 2018, %", reg["East Asia & Pacific"], 30.1, 1)
check("Europe & Central Asia share 2018, %", reg["Europe & Central Asia"], 27.4, 1)
check("North America share 2018, %", reg["North America"], 26.5, 1)

# Wealth and Work
g90 = wb[wb.Year == 1990]
reg90 = g90.groupby("Region")[GDP].sum() / g90[GDP].sum() * 100
check("East Asia & Pacific share 1990, %", reg90["East Asia & Pacific"], 20.2, 1)
check("Europe & Central Asia share 1990, %", reg90["Europe & Central Asia"], 38.8, 1)
check("South Asia share 1990, %", reg90["South Asia"], 1.8, 1)
check("South Asia share 2018, %", reg["South Asia"], 4.1, 1)


def world_pc(y):
    d = wb[(wb.Year == y)].dropna(subset=[GDP, GDPPC])
    return d[GDP].sum() / d.Population.sum()


check("World GDP per person 1990, $", world_pc(1990), 4398, 0)
check("World GDP per person 2018, $", world_pc(2018), 11366, 0)


def group_pc(group, y=2018):
    d = wb[(wb.Year == y) & (wb.IncomeGroup == group)].dropna(subset=[GDP, GDPPC])
    return d[GDP].sum() / d.Population.sum()


oecd, low = group_pc("High income: OECD"), group_pc("Low income")
check("GDP per person, rich OECD countries, $", oecd, 46347, 0)
check("GDP per person, low income countries, $", low, 739, 0)
check("Rich OECD against low income, times", oecd / low, 63, 0)
u = wb[wb.Year == 2018]
check("Unemployment, Middle East & North Africa, %", avg(UNEMP, 2018, Region="Middle East & North Africa"), 9.2, 1)
check("Unemployment, South Asia, %", avg(UNEMP, 2018, Region="South Asia"), 3.2, 1)
check("Countries above 10% unemployment", (u[UNEMP] > 10).sum(), 43, 0)
check("South Africa unemployment, %", u.loc[u["Country Name"] == "South Africa", UNEMP].iloc[0], 27.0, 1)

# Health and Population
check("Average life expectancy 1960, years", avg(LE, 1960), 54.0, 1)
check("Average life expectancy 2017, years", avg(LE, 2017), 72.6, 1)
check("South Asia life expectancy 1960", avg(LE, 1960, Region="South Asia"), 41.4, 1)
check("South Asia life expectancy 2017", avg(LE, 2017, Region="South Asia"), 71.1, 1)
check("Sub-Saharan Africa life expectancy 2017", avg(LE, 2017, Region="Sub-Saharan Africa"), 62.2, 1)
check("Sub-Saharan Africa gain since 1960, years",
      avg(LE, 2017, Region="Sub-Saharan Africa") - avg(LE, 1960, Region="Sub-Saharan Africa"), 21.2, 1)
le17 = wb[wb.Year == 2017].dropna(subset=[LE])
check("Central African Republic life expectancy", le17.loc[le17["Country Name"] == "Central African Republic", LE].iloc[0], 52.2, 1)
check("Hong Kong life expectancy", le17[LE].max(), 84.7, 1)
check("Sub-Saharan Africa infant mortality 1990", avg(IMR, 1990, Region="Sub-Saharan Africa"), 95.3, 1)
check("Sub-Saharan Africa infant mortality 2018", avg(IMR, 2018, Region="Sub-Saharan Africa"), 46.0, 1)
check("North America infant mortality 2018", avg(IMR, 2018, Region="North America"), 4.9, 1)
check("Average infant mortality 1990", avg(IMR, 1990), 49.0, 1)
check("Average infant mortality 2018", avg(IMR, 2018), 21.3, 1)
check("Low income births per 1,000", avg(BIRTH, 2017, IncomeGroup="Low income"), 34.5, 1)
check("Rich OECD births per 1,000", avg(BIRTH, 2017, IncomeGroup="High income: OECD"), 10.6, 1)
bd = wb[wb.Year == 2017].dropna(subset=[BIRTH, DEATH])
more = bd[bd[DEATH] > bd[BIRTH]]
check("Countries with more deaths than births", len(more), 21, 0)
check("Of which in Europe & Central Asia", (more.Region == "Europe & Central Asia").sum(), 19, 0)

# Connected World
check("Average internet use 2000, %", avg(NET, 2000), 8.8, 1)
check("Average internet use 2017, %", avg(NET, 2017), 55.3, 1)
check("Internet use, rich OECD countries 2017, %", avg(NET, 2017, IncomeGroup="High income: OECD"), 85.8, 1)
check("Internet use, low income countries 2017, %", avg(NET, 2017, IncomeGroup="Low income"), 13.8, 1)
n = wb[wb.Year.isin([2000, 2017])]
half = n[n[NET] > 50].groupby("Year").size()
check("Countries with more than half online, 2000", half.get(2000, 0), 2, 0)
check("Countries with more than half online, 2017", half.get(2017, 0), 120, 0)
check("Countries reporting internet use in 2018", wb[(wb.Year == 2018)][NET].notna().sum(), 72, 0)
check("Electricity, rich OECD countries 2014, kWh", avg(KWH, 2014, IncomeGroup="High income: OECD"), 9680, 0)
check("Electricity, low income countries 2014, kWh", avg(KWH, 2014, IncomeGroup="Low income"), 214, 0)

# Human Development
def havg(col, y, **f):
    d = hd[hd.Year == y]
    for k, v in f.items():
        d = d[d[k] == v]
    return d[col].mean()


check("Average HDI 1990", havg("HDI", 1990), 0.599, 3)
check("Average HDI 2019", havg("HDI", 2019), 0.727, 3)
check("Average HDI 2021", havg("HDI", 2021), 0.721, 3)
p = hd.pivot_table(index="Country Code", columns="Year", values="HDI")
check("Countries whose HDI fell in 2020", (p[2020] < p[2019]).sum(), 166, 0)
check("Countries reporting HDI in 2020", p[[2019, 2020]].dropna().shape[0], 191, 0)
check("Countries whose HDI fell in 2021", (p[2021] < p[2020]).sum(), 97, 0)
check("Countries still below 2019 in 2021", (p[2021] < p[2019]).sum(), 156, 0)
check("Very high development countries 1990", (p[1990] >= 0.8).sum(), 16, 0)
check("Very high development countries 2021", (p[2021] >= 0.8).sum(), 66, 0)
check("North America HDI 2021", havg("HDI", 2021, Region="North America"), 0.929, 3)
check("Sub-Saharan Africa HDI 2021", havg("HDI", 2021, Region="Sub-Saharan Africa"), 0.543, 3)

# Women and Equality
check("Women in parliament 1990, %", havg("Women in Parliament", 1990), 10.6, 1)
check("Women in parliament 2021, %", havg("Women in Parliament", 2021), 24.7, 1)
check("Women in the labour force 2021, %", havg("Labour Force Female", 2021), 50.2, 1)
check("Men in the labour force 2021, %", havg("Labour Force Male", 2021), 69.9, 1)
check("Women in labour force, Middle East & North Africa, %",
      havg("Labour Force Female", 2021, Region="Middle East & North Africa"), 28.2, 1)
h21 = hd[hd.Year == 2021]
check("Women's income per $100 of men's", h21["GNI per Capita Female"].mean() / h21["GNI per Capita Male"].mean() * 100, 60, 0)
check("Women's life expectancy 2021", h21["Life Expectancy Female"].mean(), 74.0, 1)
check("Men's life expectancy 2021", h21["Life Expectancy Male"].mean(), 68.7, 1)
check("Gender Inequality Index, Sub-Saharan Africa", havg("Gender Inequality Index", 2021, Region="Sub-Saharan Africa"), 0.552, 3)
check("Rwanda women in parliament, %", h21.loc[h21["Country Code"] == "RWA", "Women in Parliament"].iloc[0], 55.7, 1)

# Country Profile: Nigeria
ng = wb[wb["Country Code"] == "NGA"].set_index("Year")
check("Nigeria GDP 2018, $ billion", ng.loc[2018, GDP] / 1e9, 397.0, 1)
check("Nigeria GDP rank 2018", int(g18[GDP].rank(ascending=False)[g18["Country Code"] == "NGA"].iloc[0]), 29, 0)
check("Economies ranked in 2018", g18[GDP].notna().sum(), 183, 0)
check("Nigeria GDP per person 2018, $", ng.loc[2018, GDPPC], 2028, 0)
check("Nigeria life expectancy 2017", ng.loc[2017, LE], 54.0, 1)
check("Nigeria infant mortality 2018", ng.loc[2018, IMR], 75.7, 1)
check("Nigeria internet use 2017, %", ng.loc[2017, NET], 42.0, 1)
check("Nigeria unemployment 2018, %", ng.loc[2018, UNEMP], 6.0, 1)

bad = [r for r in results if not r[0]]
for ok, label, got, exp in results:
    print(f"{'ok  ' if ok else 'FAIL'} {label}: {got} (report says {exp})")
print(f"\n{len(results) - len(bad)} of {len(results)} figures match.")
sys.exit(1 if bad else 0)
