import pandas as pd
import numpy as np


def load_csv(path: str) -> pd.DataFrame:

    # Try common encodings; fallback to default.
    for enc in ("utf-8", "utf-8-sig", "latin1"):
        try:
            return pd.read_csv(path, encoding=enc)
        except Exception:
            pass
    return pd.read_csv(path)


def dataset_overview(df: pd.DataFrame) -> dict:
    missing = df.isna().sum().reset_index()
    missing.columns = ["column", "missing"]

    return {
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "column_names": list(df.columns),
        "missing_values": missing[missing["missing"] > 0].sort_values("missing", ascending=False),
        "dtypes": {c: str(t) for c, t in df.dtypes.items()},
    }


def full_analysis(df: pd.DataFrame) -> dict:
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()

    # Basic numeric stats for all numeric columns
    numeric_stats = {}
    for c in numeric_cols:
        s = df[c]
        numeric_stats[c] = {
            "count": int(s.count()),
            "mean": float(s.mean()) if s.count() else None,
            "min": float(s.min()) if s.count() else None,
            "max": float(s.max()) if s.count() else None,
        }

    # Category distribution
    cols_lower = {c.lower(): c for c in df.columns}

    def find_col(*cands):
        for cand in cands:
            if cand.lower() in cols_lower:
                return cols_lower[cand.lower()]
        return None

    category_col = find_col("Category")
    city_col = find_col("City")
    product_col = find_col("Product")

    cat_dist = pd.DataFrame()
    if category_col is not None:
        cat_dist = df.groupby(category_col, dropna=False).size().reset_index(name="count")
        cat_dist = cat_dist.rename(columns={category_col: "Category"})

    city_dist = pd.DataFrame()
    if city_col is not None:
        city_dist = df.groupby(city_col, dropna=False).size().reset_index(name="count")
        city_dist = city_dist.rename(columns={city_col: "City"})

    # Product sales best-supporting analysis
    # Find Sales column if available
    sales_col = find_col("Sales")
    product_sales = pd.DataFrame()
    if product_col is not None and sales_col is not None:
        product_sales = (
            df.groupby(product_col, dropna=False)[sales_col]
            .sum(numeric_only=True)
            .reset_index()
            .rename(columns={product_col: "Product", sales_col: "TotalSales"})
            .sort_values("TotalSales", ascending=False)
        )

    return {
        "total_records": int(df.shape[0]),
        "numeric_columns": numeric_cols,
        "numeric_stats": numeric_stats,
        "category_distribution": cat_dist,
        "city_distribution": city_dist,
        "product_sales": product_sales,
    }

