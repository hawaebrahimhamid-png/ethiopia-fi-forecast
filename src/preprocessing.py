import pandas as pd


def add_year(df):
    df = df.copy()

    df["Year"] = pd.to_datetime(
        df["observation_date"]
    ).dt.year

    return df


def get_indicator(df, indicator):
    return df[
        df["indicator"] == indicator
    ].copy()


def calculate_growth(df):
    df = df.sort_values("Year").copy()

    df["Growth"] = df["value_numeric"].diff()

    return df
