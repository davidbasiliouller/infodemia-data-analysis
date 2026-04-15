# Infodemia Data Analysis

Exploratory data analysis for a survey study on **infodemic aspects in digital platforms**, conducted as part of *Projeto Integrador I* at IFC – Campus São Bento do Sul.

The research collected 170 responses from social media users and investigated behaviors around misinformation, fake news exposure, content sharing habits, and trust in digital platforms. The findings were published in a chapter submitted to [CGI.br (Comitê Gestor da Internet no Brasil)](https://cgi.br/).

---

## Publication

> **Aspectos de Infodemia nas Plataformas Digitais**  
> David Basilio Uller, Bruno Souza Belli, Rafael Logan de Souza Nobre, Carlos Gouvea, Regina Marin  
> *IFC – Instituto Federal Catarinense / UFPR – Universidade Federal do Paraná*

---

## Dataset

`data/survey_responses.csv` — anonymized survey responses (170 participants, 20 questions).

The original dataset was collected via Google Forms between October 1–14, 2024. The timestamp column was removed prior to publication in compliance with the **LGPD** (Lei Geral de Proteção de Dados). All other responses are categorical/multiple-choice and contain no personally identifiable information.

**Survey topics covered:**
- Demographic profile (age, gender, education, income)
- Social media usage patterns
- Content sharing behavior
- News verification habits
- Trust levels in social media content
- Experience with and reactions to fake news

---

## Project Structure

```
infodemia-data-analysis/
├── data/
│   └── survey_responses.csv       # Anonymized survey data (LGPD-compliant)
├── analysis/
│   ├── general/                   # Univariate distribution plots per question
│   │   ├── age_distribution.py
│   │   ├── gender_distribution.py
│   │   ├── education_distribution.py
│   │   ├── income_distribution.py
│   │   ├── social_media_usage_frequency.py
│   │   ├── sharing_groups.py
│   │   ├── main_info_sources.py
│   │   ├── news_verification.py
│   │   ├── frequency_dubious_news.py
│   │   ├── trust_in_social_media_news.py
│   │   ├── intentional_fake_news_sharing.py
│   │   ├── inadvertent_fake_news_sharing.py
│   │   ├── targeted_by_fake_news.py
│   │   ├── reaction_to_false_news.py
│   │   └── target_reaction.py
│   └── correlations/              # Cross-variable analyses (crosstabs, grouped bars)
│       ├── age_vs_usage_frequency.py
│       ├── age_vs_news_verification.py
│       ├── education_vs_verification.py
│       ├── education_vs_content_type.py
│       ├── education_vs_news_trust.py
│       ├── sharing_groups_vs_verification.py
│       ├── usage_frequency_vs_news_trust.py
│       ├── sharing_freq_vs_fake_news_freq.py
│       ├── sharing_freq_vs_intentional_fake.py
│       ├── platform_vs_dubious_news_freq.py
│       ├── income_vs_info_source.py
│       ├── discovered_fake_vs_trust.py
│       ├── info_source_vs_news_trust.py
│       ├── shared_fake_vs_verification.py
│       ├── political_content_sharers.py
│       └── youth_sharing_analysis.py
├── requirements.txt
└── README.md
```

---

## Key Findings

- **94.7%** of respondents access social media daily or multiple times per day
- **WhatsApp** (36.3%) and **Instagram** (31.8%) are the dominant platforms
- **59.4%** rely primarily on social media as their main news source
- **55.9%** rate their trust in social media content as *moderate*, with only 5.9% reporting high trust
- **98.8%** stated they would not intentionally share false information
- **49.4%** frequently encounter dubious or false content
- **28.2%** have been directly targeted by fake news

---

## Stack

- **Python** 3.x
- **pandas** — data loading and manipulation
- **matplotlib** — base plotting
- **seaborn** — statistical visualizations (countplots, heatmaps, grouped bar charts)

---

## Setup

```bash
git clone https://github.com/davidbasiliouller/infodemia-data-analysis.git
cd infodemia-data-analysis
pip install -r requirements.txt
python analysis/general/age_distribution.py
```

---

## License

Dataset released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code under MIT License.
