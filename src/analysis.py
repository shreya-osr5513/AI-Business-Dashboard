def get_kpis(df):
    total_revenue = df['Sales'].sum()
    total_profit = df['Profit'].sum()

    top_category = df.groupby('Category')['Sales'].sum().idxmax()

    monthly_sales = df.groupby(
        df['Order Date'].dt.to_period('M')
    )['Sales'].sum()

    category_sales = df.groupby('Category')['Sales'].sum()

    region_profit = df.groupby('Region')['Profit'].sum()

    return {
        "revenue": total_revenue,
        "profit": total_profit,
        "top_category": top_category,
        "monthly_sales": monthly_sales,
        "category_sales": category_sales,
        "region_profit": region_profit
    }