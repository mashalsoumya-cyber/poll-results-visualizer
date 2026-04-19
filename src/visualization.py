import os
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud


def ensure_output_folder():
    os.makedirs("outputs", exist_ok=True)


def plot_option_votes(option_df):
    ensure_output_folder()
    plt.figure(figsize=(8, 5))
    sns.barplot(data=option_df, x="Option", y="Votes")
    plt.title("Votes by Option")
    plt.tight_layout()
    plt.savefig("outputs/bar_chart_votes.png")
    plt.close()


def plot_option_share_pie(option_df):
    ensure_output_folder()
    plt.figure(figsize=(7, 7))
    plt.pie(option_df["Votes"], labels=option_df["Option"], autopct="%1.1f%%", startangle=90)
    plt.title("Option Share Distribution")
    plt.tight_layout()
    plt.savefig("outputs/pie_chart_share.png")
    plt.close()


def plot_regionwise_stacked(region_df):
    ensure_output_folder()
    region_df.plot(kind="bar", stacked=True, figsize=(10, 6))
    plt.title("Region-wise Option Comparison")
    plt.ylabel("Votes")
    plt.tight_layout()
    plt.savefig("outputs/regionwise_stacked.png")
    plt.close()


def plot_daily_trend(daily_df):
    ensure_output_folder()
    plt.figure(figsize=(9, 5))
    plt.plot(daily_df["Date"], daily_df["Responses"], marker="o")
    plt.title("Daily Poll Response Trend")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("outputs/daily_trend.png")
    plt.close()


def plot_wordcloud(feedback_series):
    ensure_output_folder()
    text = " ".join(feedback_series.astype(str).tolist())
    if text.strip():
        wc = WordCloud(width=900, height=400, background_color="white").generate(text)
        plt.figure(figsize=(12, 5))
        plt.imshow(wc, interpolation="bilinear")
        plt.axis("off")
        plt.tight_layout()
        plt.savefig("outputs/feedback_wordcloud.png")
        plt.close()