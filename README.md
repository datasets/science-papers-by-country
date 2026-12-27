China published 933,000 science papers in 2023, and the United States 431,000. Twenty years earlier America published nearly four times as many as China. This dataset counts papers in science and engineering journals and conferences for 197 countries and territories, in total and per million people, from 1996 to 2023.

## What stands out

- **China passed the United States in 2017** and the whole European Union in 2019. It now writes 29% of the world's science papers, up from 7% in 2003. America's share fell from 27% to 13%.
- **India moved from 11th in 2003 to third.** It passed Britain, then Germany, and has more than doubled its papers since 2016.
- **Indonesia went from 60th in 2010 to 17th in 2023**, with 28 times as many papers.
- **Per person, small rich countries lead.** Denmark published 2,600 papers per million people in 2023, taking first place from Switzerland. China published 660.
- **America, Britain, Germany and Japan all published fewer papers in 2023 than in 2021.**

## Data

- `data/by-country.csv`: papers, population and papers per million people, by country and year.
- `data/by-region.csv`: the same for the world and the World Bank's regions, income groups and other groupings. They overlap, so don't add them up.

## Caveats

- **This counts papers, not how good they are.**
- **Papers written by people in several countries are split between them**, so each paper counts once in the world total. Count every paper a country had a hand in, and China's lead is smaller: 1.0 million to 570,000 in 2023, by [the National Science Foundation's own count](https://ncses.nsf.gov/pubs/nsb20257).
- **Papers without an English title and abstract are missing.** The counts come from the Scopus database, which requires both, so work without them is left out, whatever language it is written in.
- **Compare years from 2003 on.** Figures for 1996 to 2002 come from earlier editions of the source, and the World Bank says they may not be strictly comparable. The charts start in 2003.
- **Taiwan is not listed**, because the World Bank has no figures for it. Hong Kong and Macao have none for papers.
- **Newly independent countries are blank until the source counts them separately**: Timor-Leste until 2003, Serbia and Montenegro until 2007, Kosovo until 2008 and South Sudan until 2011. The source prints zero for those years.
- **The whole series can shift when it is updated**, because each edition counts from a new copy of the database.
- **Only science and engineering are covered**, medicine included. Most of the humanities are not.

## Source and licence

US National Science Foundation, Science and Engineering Indicators, as published in the World Bank's World Development Indicators: [scientific and technical journal articles](https://data.worldbank.org/indicator/IP.JRN.ARTC.SC), with the World Bank's [population](https://data.worldbank.org/indicator/SP.POP.TOTL) figures; retrieved 26 December 2026. The World Bank marks both CC BY 4.0, and this dataset is CC BY 4.0. Credit: The World Bank: World Development Indicators: National Science Foundation. The rate per million people is DataHub's.

## Upkeep

Updated monthly by a job that fetches the series and checks them before publishing. New years arrive about once a year. Figures quoted here and on the charts are as of 26 December 2026.
