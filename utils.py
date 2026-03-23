def assign_segment_labels(df):
    segment_names = {}

    for Cluster in df['cluster'].unique():
        group = df[df['cluster'] == Cluster]

        avg_income = group['Annual Income (k$)'].mean()
        avg_spending = group['Spending Score (1-100)'].mean()

        if avg_income > 70 and avg_spending > 70:
            segment_names[Cluster] = "Premium Customers"
        elif avg_income < 40 and avg_spending < 40:
            segment_names[Cluster] = "Low Value Customers"
        elif avg_spending > 70:
            segment_names[Cluster] = "High Spenders"
        else:
            segment_names[Cluster] = "Average Customers"

    df['segment'] = df['cluster'].map(segment_names)
    return df


def marketing_recommendation(segment):
    strategies = {
        "Premium Customers": "Offer VIP deals and loyalty rewards",
        "High Spenders": "Upsell premium products",
        "Low Value Customers": "Give discounts to increase engagement",
        "Average Customers": "Send personalized offers"
    }

    return strategies.get(segment, "General marketing campaign")