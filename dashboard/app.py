import streamlit as st
import pandas as pd
import plotly.express as px


st.title("Ethiopia Financial Inclusion Dashboard")




# ==========================
# Overview Page
# ==========================

st.header("Overview")


st.markdown(
"""
## Financial Inclusion Overview

This section provides a summary of current financial inclusion indicators,
including account ownership, digital payment activity, and transaction channel development.
"""
)


# Current Metrics

data = pd.read_excel(
    "data/processed/ethiopia_fi_enriched.xlsx"
)


current_account = (
    data[
        data["indicator"]=="Account Ownership Rate"
    ]
    ["value_numeric"]
    .max()
)


current_activity = (
    data[
        data["indicator"]=="Mobile Money Activity Rate"
    ]
    ["value_numeric"]
    .max()
)


current_ratio = 1.08


# Metric Cards

col1, col2, col3 = st.columns(3)


with col1:
    st.metric(
        "Account Ownership",
        f"{current_account}%"
    )


with col2:
    st.metric(
        "Mobile Money Activity",
        f"{current_activity}%"
    )


with col3:
    st.metric(
        "P2P / ATM Ratio",
        current_ratio
    )


# Growth Highlight

account_growth = (
    70 - 22
)


st.subheader("Growth Highlight")


st.write(
    f"Account ownership increased by {account_growth} percentage points between 2014 and 2025."
)

st.header("Trends")

st.markdown("""
## Financial Inclusion Trends

This section allows users to explore historical trends in key financial inclusion indicators using interactive visualizations.
""")

account_trend = data[
    data["indicator"] == "Account Ownership Rate"
].copy()

account_trend["Year"] = pd.to_datetime(
    account_trend["observation_date"]
).dt.year

account_trend = (
    account_trend
    .groupby("Year")["value_numeric"]
    .mean()
    .reset_index()
)

st.markdown(
"""
### Historical Account Ownership

The chart below shows how account ownership has changed over time.
"""
)



account_fig = px.line(
    account_trend,
    x="Year",
    y="value_numeric",
    markers=True,
    title="Account Ownership Rate"
)

st.plotly_chart(
    account_fig,
    key="account_trend_chart"
)


mobile_trend = data[
    data["indicator"] == "Mobile Money Activity Rate"
].copy()

mobile_trend["Year"] = pd.to_datetime(
    mobile_trend["observation_date"]
).dt.year


mobile_fig = px.line(
    mobile_trend,
    x="Year",
    y="value_numeric",
    markers=True,
    title="Mobile Money Activity Rate"
)

st.plotly_chart(
    mobile_fig,
    key="mobile_trend_chart"
)

st.markdown(
"""
### Mobile Money Activity

This chart shows historical mobile money activity levels available in the dataset.
"""
)

years = sorted(account_trend["Year"].unique())

selected_years = st.select_slider(
    "Select Year Range",
    options=years,
    value=(years[0], years[-1])
)


filtered_account = account_trend[
    (account_trend["Year"] >= selected_years[0]) &
    (account_trend["Year"] <= selected_years[1])
]


channels = data[
    data["indicator"].isin([
        "Account Ownership Rate",
        "Mobile Money Activity Rate"
    ])
].copy()

channels["Year"] = pd.to_datetime(
    channels["observation_date"]
).dt.year



channel_fig = px.line(
    channels,
    x="Year",
    y="value_numeric",
    color="indicator",
    markers=True,
    title="Channel Comparison"
)

st.plotly_chart(
    channel_fig,
    key="channel_comparison_chart"
)

st.markdown(
"""
### Channel Comparison

This visualization compares historical trends in account ownership and mobile money activity.
"""
)

st.header("Forecasts")


forecast_table = pd.read_csv(
    "data/processed/access_forecast_2025_2027.csv"
)


scenario = st.selectbox(
    "Choose Scenario",
    [
        "Optimistic",
        "Base",
        "Pessimistic"
    ]
)


scenario_data = pd.DataFrame(
    {
        "Year": [2025,2026,2027],
        "Optimistic": forecast_table["Forecast"] + 5,
        "Base": forecast_table["Forecast"],
        "Pessimistic": forecast_table["Forecast"] - 5
    }
)


fig = px.line(
    scenario_data,
    x="Year",
    y=scenario,
    markers=True,
    title=f"{scenario} Forecast Scenario"
)


st.plotly_chart(
    fig,
    key="forecast_chart"
)


st.subheader("Forecast Table")


st.dataframe(
    forecast_table
)

csv = forecast_table.to_csv(index=False)

st.download_button(
    label="Download Forecast CSV",
    data=csv,
    file_name="access_forecast_2025_2027.csv",
    mime="text/csv"
)

st.header("Inclusion Projections")

projection = pd.DataFrame(
    {
        "Year":[2025,2026,2027],
        "Optimistic":[72,78,85],
        "Base":[70,73,76],
        "Pessimistic":[68,69,70]
    }
)

projection_scenario = st.selectbox(
    "Select Projection Scenario",
    [
        "Optimistic",
        "Base",
        "Pessimistic"
    ]
)
fig = px.line(
    projection,
    x="Year",
    y=projection_scenario,
    markers=True,
    title=f"{projection_scenario} Financial Inclusion Projection"
)


fig.add_hline(
    y=60,
    line_dash="dash",
    annotation_text="60% Target"
)


st.plotly_chart(
    fig,
    key="projection_chart"
)



st.subheader("Key Projected Milestones")


milestones = pd.DataFrame(
    {
        "Year":[2025,2026,2027],
        "Expected Milestone":[
            "Digital payment adoption continues",
            "Mobile money ecosystem expansion",
            "Further progress toward inclusion target"
        ]
    }
)


st.dataframe(
    milestones
)

st.header("Consortium Insights")

st.markdown("""
## Key Questions

This section summarizes the main findings from the analysis and forecasts.
""")

st.subheader(
    "1. What does the model predict?"
)

st.write(
    """
The forecasts suggest continued improvement in account ownership and digital payment usage between 2025 and 2027 under the baseline scenario.
"""
)


st.subheader(
    "2. Which events have the largest potential impact?"
)

st.write(
    """
Major drivers include Telebirr expansion, M-Pesa Ethiopia adoption, the Digital Ethiopia 2025 Strategy, and continued investment in digital payment infrastructure.
"""
)

st.subheader(
    "3. What are the key uncertainties?"
)

st.write(
    """
The main uncertainties are limited historical observations, future policy changes, economic conditions, and the pace of digital financial service adoption.
"""
)
