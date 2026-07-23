# Task 1: Data Exploration and Enrichment

## Objective

The objective of this task was to understand the structure of the Ethiopia Financial Inclusion starter dataset and enrich it with additional information that can improve forecasting of financial inclusion indicators, particularly for the **Access** and **Usage** pillars.

---

## Work Completed

### 1. Data Loading

Successfully loaded the following datasets:

* Main dataset (`ethiopia_fi_unified_data.xlsx`)
* Impact Links (`Impact_sheet`)
* Reference Codes (`reference_codes.xlsx`)

These datasets were explored using Pandas to understand their structure and relationships.

---

### 2. Schema Exploration

The dataset contains multiple record types stored in a unified table.

The following record types were examined:

* **Observation** – Actual measured values from surveys, reports, and operators.
* **Event** – Policies, product launches, market entries, infrastructure projects, and milestones.
* **Target** – Official financial inclusion targets.

The **Impact_sheet** was analyzed to understand how events are linked to financial inclusion indicators through the `parent_id` field.

---

### 3. Exploratory Data Analysis

The following analyses were performed:

* Examined dataset dimensions and column names.
* Inspected data types and missing values.
* Counted records by:

  * Record Type
  * Pillar
  * Source Type
  * Confidence Level
* Identified the observation date range.
* Listed all unique indicator codes and their frequency.
* Reviewed existing financial inclusion events.
* Explored modeled impact relationships contained in the Impact Sheet.

---

### 4. Dataset Enrichment

To improve forecasting capability, the dataset was enriched with additional records from reliable sources.

#### Added Event

* **Record ID:** EVT_NEW_001
* **Event:** Digital Ethiopia 2025 Strategy Launch
* **Category:** Policy
* **Purpose:** Represents a national digital transformation initiative expected to improve digital infrastructure and financial inclusion.

---

#### Added Observations

**OBS_NEW_001**

* Indicator: Telebirr Registered Users
* Value: 58.61 million users
* Source: Ethio Telecom Half-Year Business Performance Report

**OBS_NEW_002**

* Indicator: Mobile Money Accounts
* Value: 90 million accounts
* Source: World Bank

These observations provide additional information useful for forecasting digital financial service adoption.

---

#### Added Impact Link

**IMP_NEW_001**

* Parent Event: EVT_NEW_001
* Related Indicator: ACC_4G_COV
* Impact Direction: Increase
* Impact Magnitude: Medium
* Lag: 24 months

This impact link models the expected positive relationship between digital transformation policies and improvements in mobile network coverage.

---

## Data Sources

The additional records were collected from publicly available and reliable sources, including:

* Ministry of Innovation and Technology
* Ethio Telecom
* World Bank

Each new record includes:

* Source URL
* Original Text
* Confidence Level
* Collector Name
* Collection Date
* Notes

---

## Output Files

The enriched datasets were saved in the `data/processed/` directory.

```
data/
└── processed/
    ├── ethiopia_fi_enriched.xlsx
    └── impact_links_enriched.xlsx
```

Documentation of all additions is available in:

```
data_enrichment_log.md
```

---

## Summary

Task 1 successfully explored the Ethiopia Financial Inclusion dataset, analyzed its schema and relationships, and enriched it with new observations, events, and impact links from reliable sources. The enriched dataset provides a stronger foundation for the forecasting tasks in the subsequent stages of the project.


# Task 2: Exploratory Data Analysis (EDA)

## Objective

The objective of Task 2 was to explore Ethiopia's financial inclusion dataset to identify trends, data quality issues, and factors influencing financial inclusion outcomes.

## Analysis Performed

### 1. Dataset Overview
- Analyzed dataset structure by record type, pillar, and source type.
- Evaluated confidence levels and data completeness.
- Identified indicators with limited historical coverage.

### 2. Access Analysis
- Analyzed Ethiopia's account ownership trend (2014–2024).
- Calculated growth between survey periods.
- Evaluated gender differences in account ownership.

**Key findings:**
- Account ownership increased over time but slowed between 2021 and 2024.
- Growth changed from:
  - 2014–2017: +13 percentage points
  - 2017–2021: +11 percentage points
  - 2021–2024: +3 percentage points
- Gender data for 2021 shows:
  - Male ownership: 56%
  - Female ownership: 36%
  - Gender gap: 20 percentage points

### 3. Usage Analysis
Analyzed:
- Mobile money adoption
- Telebirr users
- M-Pesa users
- Mobile money activity
- Digital payment transactions

**Key findings:**
- Mobile money services expanded rapidly after Telebirr and M-Pesa launches.
- Registered accounts do not always represent active usage.
- P2P transactions show increasing digital payment adoption.

### 4. Infrastructure Analysis
Analyzed:
- 4G population coverage
- Mobile subscription penetration
- ATM transaction activity

**Key findings:**
- 4G coverage increased from 37.5% to 70.8%.
- Infrastructure improvements support digital financial services.
- ATM density data was unavailable; ATM transaction activity was used as a proxy.

### 5. Event Timeline Analysis
Reviewed major financial inclusion events:

- Telebirr launch (2021)
- Safaricom Ethiopia entry (2022)
- M-Pesa launch (2023)

Events were compared with account ownership and mobile money trends.

### 6. Correlation Analysis
- Examined relationships between available indicators.
- Results are exploratory because many indicators have limited observations.
- Correlations should not be interpreted as causal effects.

### 7. Impact Link Analysis
Analyzed documented relationships between:

- Mobile money expansion
- Digital infrastructure
- Digital identity initiatives

These links represent hypotheses for future impact modeling.

## Key Insights

1. Mobile money expansion has increased digital financial service adoption.
2. Account ownership growth slowed despite rapid mobile money growth.
3. Active usage is an important measure beyond account registration.
4. Infrastructure improvements support financial inclusion.
5. Limited historical data remains the main challenge for causal analysis.

## Limitations

- Several indicators have sparse historical coverage.
- Gender and regional data are limited.
- ATM density and detailed infrastructure data are unavailable.
- Correlation and impact findings require further validation.

# Task 3: Event Impact Modeling

## Overview

This task develops an **Event–Indicator Association Model** to analyze how major financial inclusion events in Ethiopia influence key indicators.

The analysis focuses on events such as:
- Telebirr Launch
- M-Pesa Ethiopia Launch
- Digital infrastructure investments
- Financial policy changes

The goal is to identify event impacts, represent relationships between events and indicators, and validate the model using historical data.

---

## Objectives

- Analyze event-impact relationships from the enriched dataset.
- Join events with impact links using `parent_id`.
- Create an Event–Indicator Association Matrix.
- Visualize event effects using a heatmap.
- Validate estimated impacts against historical observations.
- Document methodology, assumptions, and limitations.

---

## Methodology

The analysis followed these steps:

1. Load financial inclusion data and impact links.
2. Join event records with impact relationships.
3. Create an event impact summary showing:
   - Event
   - Affected indicator
   - Impact direction
   - Estimated impact
   - Lag period
4. Build an Event–Indicator Association Matrix.
5. Visualize relationships using a heatmap.
6. Compare model expectations with historical observations.

---

## Event Impact Modeling

The model represents event effects using:

- **Impact estimates** → expected magnitude of change.
- **Impact direction** → positive or negative influence.
- **Lag months** → expected delay before effects appear.

Due to limited historical observations, lag values are used descriptively rather than as a predictive time-decay model.

---

## Validation

The Telebirr Launch was used for validation.

Observed Mobile Money Account Rate:

- 2021: **4.70%**
- 2024: **9.45%**

Observed change:

**+4.75 percentage points**

The model does not directly predict this value because no specific impact estimate exists for Mobile Money Account Rate. However, the observed growth is consistent with the expected positive influence of Telebirr on digital financial inclusion.

---

## Outputs

Generated outputs include:

- Event impact summary table
- Event–Indicator Association Matrix
- Heatmap visualization
- Validation results

Output file:
data/processed/event_indicator_matrix.csv


---

## Assumptions

- Impact estimates provided in the dataset are reasonable.
- Event effects appear after the expected lag period.
- Historical observations represent real financial inclusion changes.
- Missing relationships indicate insufficient evidence.

---

## Limitations

- Limited historical observations for some indicators.
- Some impact estimates rely on expert judgement.
- Multiple events may affect indicators at the same time.
- External economic factors are not fully modeled.

---

## Sources

Impact estimates and supporting evidence were obtained from:

- Ethiopia Financial Inclusion enriched dataset
- Ethio Telecom Reports
- EthSwitch Reports
- National Bank of Ethiopia publications
- World Bank Global Findex
- GSMA Mobile Money reports

---

## Conclusion

The Event Impact Model provides a framework for understanding how digital financial initiatives and policy changes influence financial inclusion in Ethiopia.

The analysis shows that major events such as Telebirr Launch are associated with positive changes in digital financial indicators. Future improvements can use additional data and advanced statistical models for stronger impact estimation.

# Task 4: Forecasting Access and Usage

## Objective
Forecast Ethiopia's **Account Ownership Rate** and **Digital Payment Usage** for **2025–2027** using historical financial inclusion data.

## Work Completed
- Defined forecast targets.
- Built a linear regression model for Account Ownership Rate.
- Created baseline forecasts for 2025–2027.
- Incorporated expected event impacts through scenario analysis.
- Developed optimistic, base, and pessimistic forecast scenarios.
- Quantified uncertainty using forecast ranges.
- Visualized forecast scenarios.
- Interpreted forecast results, assumptions, and limitations.
- Exported the Account Ownership forecast table.

## Outputs
- Forecasting notebook
- Access forecast table (`access_forecast_2025_2027.csv`)
- Scenario visualizations
- Forecast interpretation and documentation


# Run the Dashboard

1. Activate the virtual environment.

2. Install the required packages:

```bash
pip install -r requirements.txt

Start the Streamlit dashboard:
streamlit run dashboard/app.py


The dashboard will open in your browser at:

http://localhost:8501
