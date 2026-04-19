import pandas as pd


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # Remove duplicates
    df.drop_duplicates(inplace=True)

    # Handle missing values
    df.dropna(subset=["Date", "Region", "Age_Group", "Selected_Option", "Satisfaction"], inplace=True)

    # Standardize text columns
    text_cols = ["Region", "Age_Group", "Gender", "Question", "Selected_Option", "Feedback"]
    for col in text_cols:
        df[col] = df[col].astype(str).str.strip()

    # Convert types
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["Satisfaction"] = pd.to_numeric(df["Satisfaction"], errors="coerce")

    # Drop invalid rows after conversion
    df.dropna(subset=["Date", "Satisfaction"], inplace=True)

    # Add extra feature
    df["Feedback_Length"] = df["Feedback"].astype(str).apply(len)

    return df