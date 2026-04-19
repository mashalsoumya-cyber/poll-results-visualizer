import pandas as pd


def option_share_analysis(df: pd.DataFrame) -> pd.DataFrame:
    counts = df["Selected_Option"].value_counts().reset_index()
    counts.columns = ["Option", "Votes"]
    counts["Percentage"] = (counts["Votes"] / counts["Votes"].sum() * 100).round(2)
    return counts


def region_wise_analysis(df: pd.DataFrame) -> pd.DataFrame:
    region_counts = pd.crosstab(df["Region"], df["Selected_Option"])
    return region_counts


def age_group_analysis(df: pd.DataFrame) -> pd.DataFrame:
    age_counts = pd.crosstab(df["Age_Group"], df["Selected_Option"])
    return age_counts


def daily_trend_analysis(df: pd.DataFrame) -> pd.DataFrame:
    daily = df.groupby(df["Date"].dt.date).size().reset_index(name="Responses")
    daily.columns = ["Date", "Responses"]
    return daily


def satisfaction_summary(df: pd.DataFrame) -> pd.DataFrame:
    summary = df.groupby("Selected_Option")["Satisfaction"].mean().reset_index()
    summary.columns = ["Option", "Average_Satisfaction"]
    return summary