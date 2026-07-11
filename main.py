import argparse
import os
import analysis
from visualization import generate_chart



def question_templates():
    # These are generic and will be matched by column names.
    return [
        "Which category appears most frequently?",
        "Which city has the maximum orders?",
        "Which product generated the highest sales?",
    ]


def answer_questions(df, analysis):
    # Deterministic logic based on common column names.
    cols = {c.lower(): c for c in df.columns}

    def find_col(*candidates):
        for cand in candidates:
            if cand.lower() in cols:
                return cols[cand.lower()]
        return None

    category_col = find_col("Category")
    city_col = find_col("City")
    product_col = find_col("Product")
    sales_col = find_col("Sales")

    answers = []

    for q in question_templates():
        if "most frequently" in q:
            if category_col is None:
                answers.append("Category column not found in dataset.")
            else:
                top_cat = analysis["category_distribution"].sort_values("count", ascending=False).iloc[0]
                answers.append(
                    f"The '{top_cat['Category']}' category appears most frequently with {int(top_cat['count'])} orders."
                )

        elif "maximum orders" in q:
            if city_col is None:
                answers.append("City column not found in dataset.")
            else:
                top_city = analysis["city_distribution"].sort_values("count", ascending=False).iloc[0]
                answers.append(
                    f"'{top_city['City']}' has the maximum orders: {int(top_city['count'])}."
                )

        elif "highest sales" in q:
            if product_col is None or sales_col is None:
                answers.append("Product/Sales columns not found in dataset.")
            else:
                grp = (
                    df.groupby(product_col, dropna=False)[sales_col]
                    .sum(numeric_only=True)
                    .sort_values(ascending=False)
                )
                best_product = grp.index[0]
                best_sales = float(grp.iloc[0])
                answers.append(
                    f"'{best_product}' generated the highest total sales: {best_sales:.2f}."
                )
        else:
            answers.append("Unable to answer this question.")

    return answers


def print_dataset_summary(summary):
    print("\n=== Dataset Summary ===")
    print(f"Rows: {summary['rows']}")
    print(f"Columns: {summary['columns']}")
    print("\nColumn names:")
    for c in summary["column_names"]:
        print(f"- {c}")
    print("\nMissing values (top 20):")
    miss = summary["missing_values"].head(20)
    if miss.empty:
        print("- None")
    else:
        for _, r in miss.iterrows():
            print(f"- {r['column']}: {int(r['missing'])}")

    print("\nData types:")
    for c, t in summary["dtypes"].items():
        print(f"- {c}: {t}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", required=True, help="Path to CSV dataset")
    ap.add_argument("--output-chart", default="charts/analysis_chart.png")
    args = ap.parse_args()

    if not os.path.exists(args.csv):
        raise FileNotFoundError(f"CSV not found: {args.csv}")

    df = analyze_dataset.load_csv(args.csv)
    summary = analyze_dataset.dataset_overview(df)
    analysis = analyze_dataset.full_analysis(df)

    print_dataset_summary(summary)

    print("\n=== Q&A ===")
    answers = answer_questions(df, analysis)
    for i, a in enumerate(answers, 1):
        print(f"Q{i}) {question_templates()[i-1]}")
        print(f"   A) {a}\n")

    chart_path = args.output_chart
    explanation, chart_meta = generate_chart(df, analysis, chart_path)

    print("=== Chart Explanation ===")
    print(explanation)
    print(f"\nChart saved to: {chart_path}")


if __name__ == "__main__":
    main()

