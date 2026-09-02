# 📈 Ethiopia Financial Inclusion Forecasting

An end-to-end analytical pipeline and interactive dashboard examining Ethiopia's financial inclusion ecosystem—modeling historical access and digital payment trends, evaluating major policy and event impacts, and generating scenario-based forecasts for 2025–2027.

## Project Overview

This project analyzes Ethiopia's financial inclusion ecosystem by exploring historical data, modeling the impact of major events, forecasting key financial inclusion indicators, and developing an interactive dashboard for stakeholders.

The analysis focuses on two core dimensions of financial inclusion:

- **Access:** Account Ownership Rate
- **Usage:** Digital Payment Usage

The project combines data exploration, event impact analysis, forecasting, and visualization to support evidence-based decision making.

---

## Project Objectives

- Explore and understand Ethiopia's financial inclusion dataset.
- Enrich the dataset with additional observations, events, and impact links.
- Analyze historical trends and financial inclusion indicators.
- Model the effects of major policies, product launches, and infrastructure investments.
- Forecast financial inclusion indicators for 2025–2027.
- Build an interactive Streamlit dashboard for exploring trends, event impacts, and forecasts.

---

## Repository Structure

```text
├── dashboard/
│   └── app.py
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
├── src/
├── requirements.txt
└── README.md
```

---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Plotly
- Scikit-learn
- Streamlit
- Jupyter Notebook

---

# Task 1: Data Exploration and Enrichment

### Objective

Explore the financial inclusion dataset and enrich it with additional observations, events, and impact relationships.

### Work Completed

- Loaded and explored the unified dataset, impact links, and reference codes.
- Examined dataset structure, record types, and data quality.
- Added new observations, events, and impact links from reliable public sources.
- Documented enrichment sources and metadata.
- Saved enriched datasets for subsequent analyses.

### Outputs

- `ethiopia_fi_enriched.xlsx`
- `impact_links_enriched.xlsx`
- `data_enrichment_log.md`

---

# Task 2: Exploratory Data Analysis (EDA)

### Objective

Analyze historical financial inclusion trends and identify key drivers of access and usage.

### Analysis Performed

- Dataset overview and quality assessment.
- Account ownership trend analysis.
- Mobile money and digital payment analysis.
- Infrastructure analysis.
- Gender gap analysis.
- Event timeline analysis.
- Correlation exploration.
- Impact link analysis.

### Key Findings

- Account ownership increased over time but growth slowed after 2021.
- Mobile money adoption expanded rapidly following Telebirr and M-Pesa launches.
- Infrastructure improvements supported digital financial services.
- Limited historical observations remain the main analytical challenge.

---

# Task 3: Event Impact Modeling

### Objective

Model how major events influence financial inclusion indicators.

### Work Completed

- Joined event records with impact links.
- Built an Event–Indicator Association Matrix.
- Visualized event relationships using a heatmap.
- Validated model estimates using historical observations.
- Documented assumptions, methodology, and limitations.

### Outputs

- Event impact summary
- Event–Indicator Association Matrix
- Heatmap visualization
- Validation results

---

# Task 4: Forecasting Access and Usage

### Objective

Forecast Account Ownership Rate and Digital Payment Usage for 2025–2027.

### Work Completed

- Built a linear trend forecasting model.
- Generated baseline forecasts.
- Incorporated expected event effects through scenario analysis.
- Developed optimistic, base, and pessimistic scenarios.
- Quantified uncertainty using forecast ranges.
- Produced forecast visualizations and interpretation.

### Outputs

- Forecast notebook
- Access forecast table
- Scenario visualizations
- Forecast documentation

---

# Task 5: Interactive Dashboard

### Objective

Develop an interactive Streamlit dashboard that enables stakeholders to explore financial inclusion trends, event impacts, and forecasts.

### Dashboard Features

- Financial inclusion overview
- Key metric summary cards
- Historical trend visualizations
- Date range selector
- Channel comparison
- Forecast scenarios
- Inclusion projections
- Progress toward the 60% target
- Consortium insights
- Downloadable forecast data

### Output

- Streamlit dashboard (`dashboard/app.py`)

---

## Project Outputs

The project produces:

- Enriched financial inclusion dataset
- Event–Indicator Association Matrix
- Forecast tables
- Forecast visualizations
- Interactive Streamlit dashboard

---

## Installation

Clone the repository:

```bash
git clone https://github.com/hawaebrahimhamid/ethiopia-fi-forecast.git
cd ethiopia-fi-forecast
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Dashboard

Start the Streamlit application:

```bash
streamlit run dashboard/app.py
```

The dashboard will open in your browser at:

```text
http://localhost:8501
```

---

## Future Improvements

- Incorporate additional historical observations.
- Apply advanced forecasting techniques such as ARIMA, Prophet, or machine learning models.
- Develop quantitative event-augmented forecasting models.
- Expand regional and gender-disaggregated analyses.
- Integrate real-time financial inclusion data.

---

## Author

**Hawa Ebrahim Hamid**  
*AI.ML & Full-Stack Engineer | Kifiya AI Mastery Fellow @ 10 Academy*  
- **Email:** hawaebrahimhamid@gmail.com  
- **LinkedIn:** [linkedin.com/in/hawa-ebrahim-hamid](https://linkedin.com/in/hawa-ebrahim-hamid)
