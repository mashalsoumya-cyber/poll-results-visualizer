def generate_insights(option_df, satisfaction_df) -> list:
    insights = []

    top_option = option_df.iloc[0]
    insights.append(
        f"Top selected option is {top_option['Option']} with {top_option['Votes']} votes ({top_option['Percentage']}%)."
    )

    best_satisfaction = satisfaction_df.sort_values(by="Average_Satisfaction", ascending=False).iloc[0]
    insights.append(
        f"Highest average satisfaction is for {best_satisfaction['Option']} at {best_satisfaction['Average_Satisfaction']:.2f}."
    )

    if len(option_df) > 1:
        second_option = option_df.iloc[1]
        insights.append(
            f"Second most selected option is {second_option['Option']} with {second_option['Votes']} votes."
        )

    return insights