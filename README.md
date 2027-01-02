# Jalisa Bass | Data Engineer & Analytics Developer

**Live site:** [yellowjacketblack.github.io](https://yellowjacketblack.github.io)

This repository is the source for my public data science portfolio. It shows the work I have built, operated, and documented across the full data lifecycle: gathering requirements, building Python and SQL pipelines, analyzing results, and delivering dashboards that decision-makers can use.

I hold a Bachelor of Applied Science in Data Management & Analysis (Data Analytics concentration) from Bellevue College, with 3+ years of combined analytics and operations experience and 8+ years of customer-facing and technical work before that.

## Featured Projects

| Project | What it shows | Stack |
|---|---|---|
| **P1: Gaming and Just Chatting Stream Trends** | A Twitch analytics site tracking the top 100 live streams. An hourly pipeline collects API data into Supabase, and SQL views compute medians, 7-day averages, day-over-day changes, and top-10 audience share. | R, Python, SQL, Quarto, Supabase, GitHub Actions |
| **P2: GIRL, the Butler** | An end-to-end market-intelligence and ROI dashboard for independent resellers. It covers ingestion, TF-IDF keyword scoring, named-entity recognition, intent classification, emerging vs. declining keyword detection, and weekly ROI reporting, with role-based access for three audiences. | Python, SQL/PostgreSQL (Supabase), JavaScript, Chart.js, GitHub Actions |
| **P3: G-agent** | An autonomous Gmail agent that runs on a schedule and processes thousands of emails a day. Its run logs feed daily auto-updating charts on the project page. | Python, Plotly, GitHub Actions |

## Other Pages

- **About:** my career path, including my KBCS Radio work as a Data Analyst, and my full skills inventory
- **Contact:** links to my GitHub, UpWork, and Twine profiles, plus a message form

## How This Site Is Built

The site is static HTML and CSS hosted on GitHub Pages. One part is automated: a GitHub Actions workflow rebuilds the P3 charts every day.

1. A scheduled workflow (daily at 13:00 UTC, or on manual dispatch) checks out this repository and the G-agent repository.
2. `parse_reports.py` extracts metrics from the agent's run logs into `parsed_metrics.json`.
3. `scripts/generate_charts.py` renders interactive Plotly charts into `assets/charts/`.
4. The workflow commits the updated files, and GitHub Pages serves them.

## Repository Structure

```
.
├── index.html                  # Home page and skills overview
├── about.html                  # Background, experience, and skills
├── contact.html                # Contact links and message form
├── project1.html               # P1: Stream trends analytics
├── project2.html               # P2: GIRL, the Butler
├── project3.html               # P3: G-agent email automation
├── assets/charts/              # Auto-generated Plotly charts
├── scripts/generate_charts.py  # Chart generation script
├── parsed_metrics.json         # Metrics parsed from G-agent logs
└── .github/workflows/
    └── g-agent-charts.yml      # Daily chart rebuild workflow
```

## Technical Skills

- **Languages:** Python (pandas, NumPy, SciPy, scikit-learn), SQL, R (Shiny, tidyverse), JavaScript
- **Data platforms:** PostgreSQL, Supabase (Row Level Security, Edge Functions), Snowflake, SQLite
- **Pipelines and quality:** Apache Airflow, GitHub Actions, Ansible, dbt Tests, Great Expectations
- **Analysis:** statistical analysis, forecasting, text analytics (TF-IDF, NER, Jaccard similarity), ROI measurement
- **Visualization:** R Shiny, Chart.js, Plotly, Hex, Excel (Power Query, PivotTables)

## Contact

Reach me through the [contact page](https://yellowjacketblack.github.io/contact.html), or find me on [GitHub](https://github.com/yellowJacketblack) and [Twine](https://www.twine.net/HERanalysis).

## License

All content, including text, code, and designs, is © Jalisa Bass. Please get in touch before reusing any of it.
