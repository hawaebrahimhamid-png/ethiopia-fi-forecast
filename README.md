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
