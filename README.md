# World Economic Overview

## Project Overview

The objective of this project is to analyse how the world economy and people's lives changed across 211 countries, using World Bank development indicators from 1960 to 2018 and UNDP human development data from 1990 to 2021. I wanted to answer seven things: how large the world economy is and where it sits, how wealth and work differ between regions and income groups, how long people live and how many babies survive, who is online, how human development moved before and after 2020, how women fare against men, and how one country compares with the world.

The report is an eight page Power BI project. Every chart has its insight written underneath it, and every page opens with a headline and a short story that explains it.

![Executive Overview](images/01_overview.png)

## Scope of the Project

### Data Collection

The data comes in three files:

1. World Bank workbook (`data/raw/WorldBank.xlsx`): one row per country and year from 1960 to 2018, with region, income group, GDP, GDP per person, birth and death rates, life expectancy, infant mortality, internet use, electricity use, population density and unemployment.
2. UNDP Human Development file (`data/raw/HDI.csv`): one row per country with one column per indicator and year from 1990 to 2021, covering the Human Development Index, life expectancy, schooling, income per person, and the same measures for women and men, plus the Gender Inequality Index, women in parliament and labour force participation.
3. A data dictionary (`data/raw/world_indicators_data_dictionary.csv`) describing every field.

### Tools and Technologies

Data Source: an Excel workbook and a CSV file

ETL Tools: Power Query and Python (pandas) for data preparation

Data Modelling: a Development Indicators table (country by year, World Bank) and a Human Development table (country by year, UNDP), both carrying the World Bank region and income group so the two sources can be compared side by side

Visualization Tool: Power BI project (PBIP)

### Data Cleaning and Transformation

1. Loaded the World Bank workbook in Power Query and set the data type of every indicator, region, income group and year.
2. Reshaped the UNDP file in Python from one column per indicator and year into one row per country and year, giving 6,240 rows and 17 indicators (`python/prepare_hdi.py`, output in `data/model/hdi_long.csv`).
3. Removed the UNDP group and world totals so every row is a single country and nothing is counted twice.
4. Gave each UNDP country its World Bank region and income group. Micronesia, Laos and Nauru are not in the World Bank file, so I placed them in East Asia and Pacific by hand.
5. Grouped every country and year into the four UNDP development tiers: very high (0.800 and above), high (0.700 to 0.799), medium (0.550 to 0.699) and low (below 0.550).
6. Worked out population as GDP divided by GDP per person, so world and group figures per person are weighted by population rather than a simple average of countries.
7. Treated zero electricity use as missing, since a country cannot use no electricity.
8. Checked how many countries report each indicator each year. Coverage thins out at the end of the series (internet use has 72 countries in 2018 against more than 100 in 2017), so every headline figure uses the latest year with at least 100 countries reporting.

### Analysis Areas

How large is the world economy, and how concentrated is it in a few countries?

How has the regional split of world output changed since 1990?

How wide is the gap in income per person between rich and poor countries, and where is unemployment highest?

How much longer do people live than in 1960, and where are infant deaths still high?

Which countries have more deaths than births?

How quickly did the world get online, and does internet use follow income?

How did human development move before and after 2020?

How do women compare with men in parliament, at work, in income and in life expectancy?

How does a single country compare with its region and the world?

### Key Metrics

World GDP, share of world GDP by region and by country, and the top ten economies' share

GDP per person for the world, regions and income groups, and GDP growth per year over ten years

Unemployment rate and countries above 10% unemployment

Life expectancy and infant mortality by region and income group, and the change since 1960 and 1990

Birth and death rates, and countries with more deaths than births

Internet use, countries with more than half their people online, and electricity use per person

Average Human Development Index, countries by development tier, and countries whose score fell

Women in parliament, labour force participation for women and men, women's income per $100 of men's, and the Gender Inequality Index

Country rank in world GDP and the gap to the world average for each indicator

### Power BI Features I Used

Power Query: loads the World Bank workbook and the reshaped UNDP file and sets every column type.

Data Modelling: two country by year tables that share the same region and income group labels, so regional charts from both sources line up.

DAX: 120 measures, 99 on the World Bank table and 21 on the UNDP table. Each indicator has a data year measure that uses the year chosen on the slicer, or when no single year is chosen, the latest year with at least 100 countries reporting, so a thin year never drives a headline. Other measures cover population weighted averages, share of world and region, world rank, growth over five and ten years, change on the year, the gap to the world and region average, countries above a threshold, and the highest and lowest country for each indicator.

Navigation: a button bar at the top of every page links to all eight pages.

Report Design: a light, print friendly layout in deep indigo with a teal accent, and one coral alert colour kept for the figures that need attention. Every chart sits in its own box with its insight written underneath, and the KPI cards each carry an icon drawn in Python for this report (`python/make_icons.py`, `python/make_background.py`).

Country Profile: a country slicer redraws six trend charts (GDP, GDP per person, life expectancy, infant mortality, internet use and unemployment) for the chosen country against its region and the world.

To open the report: open `powerbi/project/World Economics.pbip` in Power BI Desktop. In Transform data, point the Source step of the Development Indicators query to `data/raw/WorldBank.xlsx` and the Human Development query to `data/model/hdi_long.csv` in your copy of this repository, then click Refresh.

## Insights

![Wealth and Work](images/02_wealth.png)

1. World GDP reached $83.9 trillion in 2018, up from $22.5 trillion in 1990. Figures are in current US dollars, so they include inflation and exchange rate movements.
2. The ten largest economies held 68.0% of world GDP. The United States and China alone held 40.7%.
3. East Asia and Pacific's share of world GDP rose from 20.2% in 1990 to 30.1% in 2018, while Europe and Central Asia's fell from 38.8% to 27.4%. South Asia more than doubled its share, from 1.8% to 4.1%.
4. World GDP per person rose from $4,398 in 1990 to $11,366 in 2018. A person in a rich OECD country produced $46,347, 63 times the $739 of a person in a low income country.
5. 43 countries had more than 10% of their labour force out of work. Middle East and North Africa had the highest regional average at 9.2%, and South Asia the lowest at 3.2%.

![Health and Population](images/03_health.png)

6. Average life expectancy across countries rose by 18.6 years, from 54.0 in 1960 to 72.6 in 2017. South Asia gained the most, from 41.4 to 71.1 years.
7. Sub-Saharan Africa gained 21.2 years but still had the lowest regional average, 62.2. The Central African Republic was lowest at 52.2 years and Hong Kong highest at 84.7.
8. Infant deaths in Sub-Saharan Africa fell from 95.3 to 46.0 per 1,000 births between 1990 and 2018, still about nine times North America's 4.9.
9. 21 countries had more deaths than births in 2017. 19 were in Europe and Central Asia; the other two were Japan and Puerto Rico.

![Connected World](images/04_connected.png)

10. Average internet use rose from 8.8% of people in 2000 to 55.3% in 2017. The number of countries with more than half their people online went from 2 to 120.
11. Being online follows income: 85.8% of people were online in rich OECD countries in 2017, against 13.8% in low income countries. All ten least connected countries are in Sub-Saharan Africa.
12. Rich OECD countries used 9,680 kWh of electricity per person, 45 times the 214 kWh used in low income countries.

![Human Development](images/05_development.png)

13. The average Human Development Index rose from 0.599 in 1990 to 0.727 in 2019, then fell to 0.721 by 2021, the first fall two years running in the data.
14. The score fell in 166 of 191 countries in 2020 and in 97 in 2021. By 2021, 156 countries were still below their 2019 level. From 2010 to 2019 only 15 to 23 countries fell each year.
15. Countries with very high development went from 16 in 1990 to 66 in 2021. China gained the most, from 0.484 to 0.768.

![Women and Equality](images/06_equality.png)

16. The average share of parliamentary seats held by women rose from 10.6% in 1990 to 24.7% in 2021. Rwanda leads with 55.7%.
17. In 2021, 50.2% of women were in the labour force against 69.9% of men. In the Middle East and North Africa only 28.2% of women were.
18. Women's estimated income was $60 for every $100 men received.
19. Women outlive men in every country, by 5.4 years on average (74.0 against 68.7). Sub-Saharan Africa has the highest Gender Inequality Index at 0.552.

![Country Profile](images/07_country.png)

20. Nigeria, shown on the Country Profile page, produced $397.0 billion in 2018 and ranked 29 of 183 economies. Output per person was $2,028, 18% of the world figure.
21. A baby born in Nigeria in 2017 could expect to live 54.0 years, 18.6 years below the world average, and 75.7 babies in every 1,000 died before their first birthday in 2018. 42.0% of Nigerians used the internet in 2017.

## Recommendations

These are proposals drawn from the data, not decisions.

1. Plan for growth and new demand in Asia. A view of the world economy built mainly on Europe and North America now misses almost a third of output.
2. Compare countries per person, not only by total GDP, and read growth in local terms as well as in US dollars.
3. Keep health spending aimed at Sub-Saharan Africa, where life expectancy is 62.2 years and infant deaths are 46.0 per 1,000 births.
4. Expect older workforces and smaller markets in the 21 countries where deaths outnumber births; migration and productivity matter more there than birth rates.
5. Design digital services in low income markets to work offline and on basic phones until access improves.
6. Treat the fall in human development since 2020 as unfinished recovery, and track schooling and health, not only income, when judging whether a country is back.
7. Treat women's work as the largest untapped labour supply in regions with low participation; childcare and safe transport are proposals worth testing.

![Findings](images/08_findings.png)

## How I Checked the Numbers

I wrote a Python script that recalculates 75 figures written on the report pages and in this README straight from the source files with pandas and compares each one with the number in the report. All 75 matched.

To run it:

```bash
pip install pandas openpyxl cairocffi
cd python
python prepare_hdi.py          # reshapes the UNDP file into data/model/hdi_long.csv
python validate_findings.py    # checks 75 figures and stops on any mismatch
python make_background.py      # the page background
python make_icons.py           # the KPI card icons
```

## Notes

GDP is in current US dollars, so growth includes inflation and currency movements. Unemployment is the ILO modelled estimate.

Regional and world averages for life expectancy, infant mortality, internet use and human development are the average of reporting countries, each country counted once. World and income group GDP per person is weighted by population.

UNDP income figures are gross national income per person in 2017 PPP dollars.
