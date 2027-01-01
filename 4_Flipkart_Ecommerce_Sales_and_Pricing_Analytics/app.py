import json
import re
from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Flipkart E-Commerce Pricing & Catalog Analytics",
    page_icon="📊",
    layout="wide",
)

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "flipkart_cleaned.csv"
KPI_PATH = BASE_DIR / "outputs" / "summary_kpis.json"
SQL_MD_PATH = BASE_DIR / "outputs" / "sql_query_results.md"
CHARTS_DIR = BASE_DIR / "charts"


@st.cache_data
def load_kpis():
    return json.loads(KPI_PATH.read_text(encoding="utf-8")) if KPI_PATH.exists() else {}


@st.cache_data
def load_sql_tables():
    if not SQL_MD_PATH.exists():
        return {}
    text = SQL_MD_PATH.read_text(encoding="utf-8")
    sections = re.split(r"^##\s+", text, flags=re.MULTILINE)[1:]
    tables = {}
    for sec in sections:
        lines = [ln.strip() for ln in sec.strip().splitlines() if ln.strip()]
        title = lines[0]
        table_lines = [ln for ln in lines[1:] if ln.startswith("|")]
        if len(table_lines) >= 3:
            headers = [h.strip() for h in table_lines[0].strip("|").split("|")]
            rows = []
            for r in table_lines[2:]:
                vals = [v.strip() for v in r.strip("|").split("|")]
                if len(vals) == len(headers):
                    rows.append(vals)
            df = pd.DataFrame(rows, columns=headers)
            for col in df.columns:
                converted = pd.to_numeric(df[col], errors="coerce")
                if converted.notna().sum() >= len(df) * 0.8:
                    df[col] = converted
            tables[title] = df
    return tables


@st.cache_data
def load_csv(src):
    return pd.read_csv(src)


def main():
    st.title("Flipkart E-Commerce Catalog, Pricing & Discount Analytics")
    st.caption("Built by Vishal Pandey | End-to-End Data Analytics Dashboard on 20,000 Real Flipkart Listings")

    kpis = load_kpis()
    sql_tables = load_sql_tables()

    if kpis:
        c1, c2, c3, c4, c5 = st.columns(5)
        c1.metric("Total Listings", f"{kpis['raw_records']:,}")
        c2.metric("Primary Categories", f"{kpis['unique_primary_categories']:,}")
        c3.metric("Median Sale Price", f"₹{kpis['median_discounted_price_inr']:,.0f}", f"MRP ₹{kpis['median_retail_price_inr']:,.0f}")
        c4.metric("Average Discount", f"{kpis['mean_discount_pct']:.2f}%", f"Median {kpis['median_discount_pct']:.0f}%")
        c5.metric("Avg Customer Rating", f"{kpis['mean_product_rating']:.2f} / 5", f"{kpis['rating_coverage_pct']:.2f}% coverage")

    tab1, tab2, tab3 = st.tabs(["Visual Analytics", "SQL Business Queries", "SKU Explorer"])

    with tab1:
        st.subheader("Executive Visual Insights (20,000 Flipkart Products)")
        charts = [
            ("01_top_categories_catalog_share.png", "Top 12 Product Categories by Catalog Volume"),
            ("02_discount_distribution_by_category.png", "Average Discount Depth (%) Across Top 12 Categories"),
            ("03_price_tier_and_discount_strategy.png", "Catalog Volume vs. Average Discount by Price Tier"),
            ("04_fk_advantage_comparison.png", "Flipkart Advantage vs. Standard Listings"),
            ("05_rating_vs_discount_analysis.png", "Customer Rating Distribution & Discount Bands"),
            ("06_top_brands_analysis.png", "Top 15 Brands by Listing Volume & Discount Depth"),
        ]
        for i in range(0, len(charts), 2):
            cols = st.columns(2)
            for col, (fname, caption) in zip(cols, charts[i : i + 2]):
                p = CHARTS_DIR / fname
                if p.exists():
                    col.image(str(p), caption=caption, use_container_width=True)

    with tab2:
        st.subheader("Interactive SQL Analytics Explorer (8 SQLite Business Queries)")
        if sql_tables:
            choice = st.selectbox("Select Business Query", list(sql_tables.keys()))
            qdf = sql_tables[choice]
            st.dataframe(qdf, use_container_width=True)
            num_cols = qdf.select_dtypes(include="number").columns.tolist()
            cat_cols = [c for c in qdf.columns if c not in num_cols]
            if cat_cols and num_cols:
                metric_col = st.selectbox("Chart Metric", num_cols)
                chart_df = qdf.set_index(cat_cols[0])[metric_col]
                st.bar_chart(chart_df)

    with tab3:
        st.subheader("Interactive Product & Brand Explorer")
        uploaded = st.file_uploader("Upload flipkart_cleaned.csv to filter all 20,000 individual SKUs", type=["csv"])
        df = load_csv(DATA_PATH) if DATA_PATH.exists() else (load_csv(uploaded) if uploaded else None)
        if df is None:
            st.info("Showing aggregated SQL & visual insights across all 20,000 SKUs in the tabs above. Upload `flipkart_cleaned.csv` here to run live row-level SKU filters.")
        else:
            top_cats = df["primary_category"].value_counts().head(20).index.tolist()
            sel_cats = st.multiselect("Primary Category (Top 20)", top_cats, default=top_cats[:5])
            min_disc = st.slider("Minimum Discount (%)", 0, 90, 0, 5)
            search = st.text_input("Search product name or brand")
            filt = df[df["primary_category"].isin(sel_cats)] if sel_cats else df
            if min_disc > 0:
                filt = filt[filt["discount_pct"].fillna(0) >= min_disc]
            if search.strip():
                filt = filt[filt["product_name"].str.contains(search, case=False, na=False) | filt["brand"].str.contains(search, case=False, na=False)]
            st.write(f"Matching SKUs: **{len(filt):,}**")
            cols = [c for c in ["product_name", "primary_category", "brand", "retail_price", "discounted_price", "discount_pct", "product_rating", "is_fk_advantage"] if c in filt.columns]
            st.dataframe(filt[cols].head(200), use_container_width=True)


if __name__ == "__main__":
    main()
