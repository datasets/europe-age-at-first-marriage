In Sweden the average first-time mother is 30 and the average first-time bride is 35. In Türkiye the bride is the younger of the two, 26 against 27. This dataset gives the average age at first marriage, for women and men, in 38 European countries since 1990, with women's average age at first birth beside it.

The two averages describe different groups. Not every mother marries, and not every bride has children, so the gap does not show what any one woman did first. People can also marry for the first time at any age. Counting only first marriages before 50, Sweden's gap is about 2.5 years, not 5.

## What stands out

- **France and Sweden have the widest gap in recent figures, about five years.** It is three years or more in Norway, Spain, Belgium, Portugal and Denmark too.
- **Spain has switched.** Until 2004 its first-time brides were younger on average than its first-time mothers. The two were level in 2005, and the mothers have been younger ever since.
- **Spain and Portugal have had the biggest rises.** In Spain women's average age at first marriage went from 26 in 1990 to 35 in 2024, a level only Sweden has also reached in these figures. In Portugal it went from 24 in 1991 to 33.5.
- **First-time brides are the younger group in only four of the 30 countries with recent figures**: Türkiye, Moldova, North Macedonia and, just, Croatia. In Poland, Greece and Switzerland the two ages are almost the same.

## Data

- `data/age-at-first-marriage.csv`: one row per country and year, with Eurostat's notes on breaks and estimates.
- `data/metropolitan-france.csv`: France without its overseas departments, 1990 to 2011. The main file has all of France from 1998.

## Caveats

- **These are not simple averages.** Eurostat works out both ages the same way, from the rate at each age, so a large generation does not pull them up or down. National figures can differ: a simple average for Spanish brides in 2024 is about 36, by our calculation.
- **Late first marriages widen the gap.** First births are rare after 45, but in Sweden about one first-time bride in ten is 50 or older. Leaving them out, the 2024 gap is about 2.5 years in Sweden and 2.3 in Spain, and close to zero or below in Poland, Greece and Switzerland. This is our calculation from Eurostat's marriages by single year of age (demo_nsinagec).
- **The latest year differs.** It is 2024 for 25 countries, but 2023 for Belgium, 2022 for France, 2021 for Denmark, Montenegro and North Macedonia, 2020 for Norway, 2019 for Ukraine, 2017 for Germany and earlier for five others. France's 2022 figure and Moldova's 2024 figure are provisional. The first chart needs both ages since 2020.
- **Some jumps are not explained.** Norway drops by almost two years in 2018, then recovers. Men in North Macedonia in 2017, 2019 and 2020 have almost the same figure as women, which looks like an error. We kept Eurostat's figures.
- **Same-sex marriages are not counted alike everywhere.** In a [2013 Eurostat survey](https://ec.europa.eu/eurostat/documents/3859598/6851536/KS-GQ-15-002-EN-N), seven countries, including Spain and Sweden, had them in their national averages; Denmark did not. We found no newer list.
- **The UK, Kosovo, Belarus, Armenia and some others are left out.** Eurostat does not allow commercial reuse of data for countries outside the EU, EFTA and the official candidates.

## Source and licence

Eurostat, [Marriage indicators](https://ec.europa.eu/eurostat/databrowser/view/demo_nind/default/table) (demo_nind) and [Fertility indicators](https://ec.europa.eu/eurostat/databrowser/view/demo_find/default/table) (demo_find), accessed 23 December 2026. Changed by DataHub: countries selected, tables joined, gap calculated. Eurostat is not responsible for this version.

Eurostat's [copyright notice](https://ec.europa.eu/eurostat/help/copyright-notice) allows reuse of its data if the source is credited, with the exception above. Its editorial content is under CC BY 4.0, the licence named in this package.

Related: [mothers' age at first birth](https://datahub.io/core/mothers-age-first-birth) and [age at first marriage in the US](https://datahub.io/core/us-age-at-first-marriage).

## Upkeep

Updated annually. A job checks Eurostat every month, runs `python3 scripts/build.py` and saves the result if it passes a data check. Figures for 2025 are due in March 2027.
