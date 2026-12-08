# Education Policy & Equity Monitor

Independent research prototype by Renata De La Fuente, developed with AI assistance.

**Research question:** How can analysts connect documented education reforms with changes in learning outcomes without confusing association with impact?

## Status: early prototype
The intended scope is all 38 OECD members, 2015–2025. Currently the repository contains a four-observation illustrative seed, a draft extraction script and an interactive Streamlit dashboard. The extraction has not been executed or validated against live sources. Full country coverage, 2025 outcomes, policy inventories and equity measures are not yet available. Seed values require source verification before research use.

## Run
```bash
pip install -r requirements.txt
streamlit run app.py
# Experimental data extraction:
python extract.py
```

## Sources and approach
- [OECD PISA](https://www.oecd.org/en/about/programmes/pisa.html): mathematics, reading and science outcomes.
- [OECD Education Policy Outlook](https://www.oecd.org/en/about/programmes/education-policy-outlook.html): documented reforms.
- [Preliminary policy brief](policy-brief.md).

The proposed workflow extracts tables, harmonises country names, audits missing observations and links policy records to country trends. Future AI-assisted policy coding should retain source passages and undergo human validation.

Policy reporting is selective, not a census. Announcement dates do not establish implementation or exposure. PISA measures enrolled 15-year-olds, not all children. Rounded means are descriptive; significance requires standard errors and survey design. No causal inference is attempted. Bolivia motivates the measurement question but is not assigned invented comparable outcomes.

This is an independent project, not an OECD product.
