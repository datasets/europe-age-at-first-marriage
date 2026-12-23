# Provenance

Retrieved 23 December 2026 with User-Agent `DataHub (datahub.io)`. ec.europa.eu's robots.txt does not bar the paths used. The raw files are on disk only, not in git, because they hold figures for countries that Eurostat's reuse permission does not cover for commercial use.

| File | URL | Last updated by Eurostat | sha256 |
|---|---|---|---|
| demo_nind.csv | https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/demo_nind/A.FAGEMAR1+MAGEMAR1.?format=SDMX-CSV | 13/11/26 23:00:00 | 6d46b400c3d7bf1ab3bc4ee429cda49c7f7975c278e21687181a56adb54e5ee5 |
| demo_find.csv | https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/demo_find/A.AGEMOTH1.?format=SDMX-CSV | 10/12/26 23:00:00 | 2d5054f84ef7d47c94ed55185fbc889281ec4dc4762113a418d2fa5078890cfa |

Indicators: FAGEMAR1 and MAGEMAR1, mean age at first marriage, females and males; AGEMOTH1, mean age of women at birth of first child.

## Terms

https://ec.europa.eu/eurostat/help/copyright-notice: "Reuse of statistical data, metadata, publications, and other dissemination tools published on this website for commercial or non-commercial purposes is authorised provided the source is acknowledged." Editorial content is licensed under CC BY 4.0. Modifications "must be stated clearly to the end user of the information. A disclaimer regarding the non-responsibility of Eurostat shall be included."

Exception, not for commercial reuse: "Data for countries other than: Member States of the European Union (EU); Member States of the European Free Trade Association (EFTA); official EU acceding and candidate countries."

Kept: the 27 members; Iceland, Liechtenstein, Norway and Switzerland; and the candidates Albania, Bosnia and Herzegovina, Georgia, Moldova, Montenegro, North Macedonia, Serbia, Türkiye and Ukraine (https://enlargement.ec.europa.eu/enlargement-policy/candidate-countries-and-potential-candidates_en, read 23 December 2026). Georgia was granted candidate status on 14 December 2023; the European Council said in June 2024 that its accession process was de facto halted, but the status stands on that site. Albania has no figure for age at first marriage and Bosnia and Herzegovina is not in either extract, so neither has rows.

Left out: Andorra, Armenia, Azerbaijan, Belarus, Kosovo (potential candidate), Monaco, Russia, San Marino, the United Kingdom, and all groups of countries (EU, euro area, EEA, EFTA).

## Definitions

Marriage metadata (https://ec.europa.eu/eurostat/cache/metadata/en/demo_nup_esms.htm, 16 March 2026): "The indicator is calculated as weighted average of the ages, where weights are the age specific first marriage rates (rate-based mean age), separately for men and women."

Fertility metadata (https://ec.europa.eu/eurostat/cache/metadata/en/demo_fer_esms.htm): age at first birth is "calculated as weighted average of the ages, where weights are the age specific fertility rates (rate-based mean age)". Both use age at last birthday, so the method is the same. The age range is not: first marriages run past 70. Limited to first marriages before 50, the 2024 mean for women is 32.7 in Sweden (35.4 at all ages by the same calculation; published 35.2) and 33.8 in Spain (35.3; published 35.2). DataHub calculation from demo_nsinagec and demo_pjan, retrieved 23 December 2026.

Germany is Eurostat's DE_TOT (East and West throughout), which equals DE from 1991. France is FR (with overseas departments, from 1998); FX is metropolitan France.

Simple average for Spanish women in 2024, 36.3: DataHub's calculation from first-time marrying women by single year of age (Eurostat demo_nsinagec), adding half a year to age at last birthday. The published rate-based figure is 35.2.

Same-sex marriages: the metadata says only that marriage data "are based on the legal civil status as recognised by the law of each country". The survey of 2013 is in Eurostat, Demographic statistics: a review of definitions and methods of collection in 44 European countries (2015), section 4.7.1 and table 4.11. It covers the averages national offices publish, not Eurostat's own.

## Changes made

Codes replaced by country names; two tables joined on country and year; rows kept only where there is a figure for age at first marriage; gap calculated; flags spelled out, and a break marked in a year without a figure moved to the next year with one. No Eurostat figure is altered.
