# Education Policy & Equity Monitor

An independent portfolio project by Renata De La Fuente exploring education outcomes, equity and documented policy reforms across OECD countries.

**[Open the interactive dashboard](https://delafuent.github.io/education-policy-equity-monitor/)**

## Scope
- 38 OECD member countries; PISA cycles 2015–2025, using the supplied harmonised dataset.
- 544 documented WERD reforms, 2015–2021.
- Interactive performance and equity indicators, country comparisons and searchable policy explorer.

## Sources and interpretation
- OECD Programme for International Student Assessment (PISA), harmonised by [Mathematical Musings](https://mathematicalmusings.org/pisa-2025/data.html). Original OECD source terms apply; figures have not been independently reconciled against official tables.
- World Education Reform Database v3, Bromley et al. (2024), [Harvard Dataverse](https://doi.org/10.7910/DVN/C0TWXM).
- Reform categories are exploratory keyword-based labels, not manually validated. Absence of a record does not imply absence of reform. WERD coverage ends in 2021 in this release. Descriptive comparisons do not establish causal effects.

## Implementation
The standalone HTML, CSS and JavaScript dashboard in `docs/index.html` embeds the processed data and requires no server or API credentials. Open it locally or use GitHub Pages.

Developed with AI-assisted coding and data preparation. This is an independent demonstration, not an official OECD product.

## Reproduction
Run `python reproduce_dashboard.py` from a cloned repository (Python 3, standard library only). It exports the published PISA and reform records as CSV and JSON and rebuilds the standalone dashboard in `reproduction/index.html`. Optionally pass `--pisa-csv path/to/pisa_trends.csv` to repeat the PISA filtering and field selection from the harmonised source CSV. This is a post-publication reconstruction, not the original preprocessing script. The WERD extraction and original keyword classification rules are not reproduced; the published reform labels are retained. Full raw-source reproducibility is therefore not yet established. The reconstruction script has not been independently execution-tested.
