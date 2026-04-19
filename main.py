from src.data_loader import load_data
from src.data_cleaning import clean_data
from src.analysis import (
    option_share_analysis,
    region_wise_analysis,
    age_group_analysis,
    daily_trend_analysis,
    satisfaction_summary,
)
from src.visualization import (
    plot_option_votes,
    plot_option_share_pie,
    plot_regionwise_stacked,
    plot_daily_trend,
    plot_wordcloud,
)
from src.insights import generate_insights


def main():
    print("Loading data...")
    df = load_data("data/poll_data.csv")

    print("Cleaning data...")
    clean_df = clean_data(df)

    print("Running analysis...")
    option_df = option_share_analysis(clean_df)
    region_df = region_wise_analysis(clean_df)
    age_df = age_group_analysis(clean_df)
    daily_df = daily_trend_analysis(clean_df)
    satisfaction_df = satisfaction_summary(clean_df)

    print("Saving outputs...")
    clean_df.to_csv("outputs/cleaned_poll_data.csv", index=False)
    option_df.to_csv("outputs/option_share_summary.csv", index=False)
    region_df.to_csv("outputs/region_wise_summary.csv")
    age_df.to_csv("outputs/age_group_summary.csv")
    daily_df.to_csv("outputs/daily_trend_summary.csv", index=False)
    satisfaction_df.to_csv("outputs/satisfaction_summary.csv", index=False)

    plot_option_votes(option_df)
    plot_option_share_pie(option_df)
    plot_regionwise_stacked(region_df)
    plot_daily_trend(daily_df)
    plot_wordcloud(clean_df["Feedback"])

    print("Generating insights...")
    insights = generate_insights(option_df, satisfaction_df)

    with open("outputs/insights.txt", "w", encoding="utf-8") as f:
        for insight in insights:
            f.write(insight + "\n")

    print("\nProject completed successfully.")
    print("\nKey Insights:")
    for insight in insights:
        print("-", insight)


if __name__ == "__main__":
    main()