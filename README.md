# healthcare-risk-analysis
# Healthcare Breach Reports Are Climbing: What the Data Shows
[Read this full one-page brief](riskanalysis.roche.1222.pdf)

I analyzed 690 healthcare data breaches reported to the U.S. Department of Health and Human Services between February 2024 and November 2026. These are breaches that each exposed health records of 500+ people, pulled from the HHS Office for Civil Rights breach portal.

## What the data shows

- **92% of breaches were hacking or IT incidents** (635 of 690). Stolen laptops and lost files are barely a rounding error.
- **About 204.5 million records were exposed** across those 690 reports.
- **Vendors (business associates) were only 19% of breaches but 59% of the exposed records** — 121 million out of 204.5 million. The biggest disasters come through third parties.
- **Monthly breach reports more than doubled**, from about 15-20 a month in early 2025 to 40-66 a month through 2026.

## Charts

![Monthly breach reports](trendbymonth.png)

![Breaches by type](breachtypes.png)

![Records exposed by entity type](recordsbyentity.png)

## What practices should take from this

1. Turn on multi-factor authentication on email and patient systems. Most break-ins are someone logging in with a stolen password. MFA stops that, and it's free.
2. Vet vendors before signing. Billing companies, EHR systems and IT providers all hold patient data. Ask what security they have and what happens if they get breached. If they can't answer, that's your answer.
3. Have a breach plan before you need one. Know who you contact, what you tell patients, and what you're legally required to report.

## How I did it

Python + pandas (analysis.py). Cleaned the raw portal export (junk column headers, text dates converted to real dates), then counted and grouped by breach type, entity type and month. Summary tables and charts are in breach_summary.xlsx.

## Data source

HHS Office for Civil Rights breach portal: reports of breaches affecting 500+ individuals, from the last 24 months, currently under investigation. Counts are breach reports, not unique individuals.
