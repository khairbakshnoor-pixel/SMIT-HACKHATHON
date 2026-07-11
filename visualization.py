import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def generate_chart(df: pd.DataFrame, analysis: dict, output_path: str):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Choose the best available distribution to chart.
    cat_dist = analysis.get("category_distribution", pd.DataFrame())
    city_dist = analysis.get("city_distribution", pd.DataFrame())
    product_sales = analysis.get("product_sales", pd.DataFrame())

    sns.set_theme(style="whitegrid")

    explanation = ""

    if isinstance(cat_dist, pd.DataFrame) and not cat_dist.empty:
        top_row = cat_dist.sort_values("count", ascending=False).iloc[0]
        best_cat = top_row["Category"]
        best_count = int(top_row["count"])
        total = int(cat_dist["count"].sum())
        share = (best_count / total) * 100 if total else 0

        fig, ax = plt.subplots(figsize=(10, 5))
        plot_df = cat_dist.sort_values("count", ascending=False).head(10)
        sns.barplot(data=plot_df, x="Category", y="count", ax=ax, palette="viridis")
        ax.set_title("Orders by Category (Top 10)")
        ax.set_xlabel("Category")
        ax.set_ylabel("Number of Orders")
        ax.tick_params(axis='x', rotation=30)

        explanation = (
            f"The '{best_cat}' category contributes the highest number of orders, "
            f"accounting for approximately {share:.1f}% of all transactions (based on category frequency)."
        )

    elif isinstance(city_dist, pd.DataFrame) and not city_dist.empty:
        top_row = city_dist.sort_values("count", ascending=False).iloc[0]
        best_city = top_row["City"]
        best_count = int(top_row["count"])
        total = int(city_dist["count"].sum())
        share = (best_count / total) * 100 if total else 0

        fig, ax = plt.subplots(figsize=(10, 5))
        plot_df = city_dist.sort_values("count", ascending=False).head(10)
        sns.barplot(data=plot_df, x="City", y="count", ax=ax, palette="mako")
        ax.set_title("Orders by City (Top 10)")
        ax.set_xlabel("City")
        ax.set_ylabel("Number of Orders")
        ax.tick_params(axis='x', rotation=30)

        explanation = (
            f"'{best_city}' has the maximum orders, representing approximately {share:.1f}% "
            f"of all transactions in the dataset."
        )

    elif isinstance(product_sales, pd.DataFrame) and not product_sales.empty:
        top_row = product_sales.iloc[0]
        best_product = top_row["Product"]
        best_sales = float(top_row["TotalSales"])

        fig, ax = plt.subplots(figsize=(10, 5))
        plot_df = product_sales.head(10)
        sns.barplot(data=plot_df, x="Product", y="TotalSales", ax=ax, palette="rocket")
        ax.set_title("Total Sales by Product (Top 10)")
        ax.set_xlabel("Product")
        ax.set_ylabel("Total Sales")
        ax.tick_params(axis='x', rotation=30)

        explanation = f"'{best_product}' generated the highest total sales: {best_sales:.2f}."

    else:
        # Fallback: histogram of first numeric column
        numeric_cols = analysis.get("numeric_columns", [])
        col = numeric_cols[0] if numeric_cols else None
        if col is None:
            raise ValueError("No chartable columns found (no Category/City/Product/Sales and no numeric columns).")

        fig, ax = plt.subplots(figsize=(10, 5))
        sns.histplot(df[col].dropna(), bins=20, kde=True, ax=ax, color="#4C72B0")
        ax.set_title(f"Distribution of {col}")
        ax.set_xlabel(col)
        ax.set_ylabel("Frequency")
        explanation = f"The chart shows the distribution of '{col}', helping identify common ranges and spread in the data."

    fig.tight_layout()
    plt.savefig(output_path, dpi=200)
    plt.close(fig)

    return explanation, {"output_path": output_path}

