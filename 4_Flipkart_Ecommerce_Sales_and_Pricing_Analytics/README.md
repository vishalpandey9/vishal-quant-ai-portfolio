# Flipkart E-Commerce Catalog, Pricing & Discount Analytics

Built by **Vishal Pandey** (B.Tech CSE | Data Analytics & Applied ML)

## Business Problem & Objective
Indian e-commerce marketplaces compete heavily on catalog breadth, promotional discounting, and trust badges. This end-to-end **Data Analytics** project analyzes **20,000 real Flipkart product listings** across **265 primary categories** and **3,499 brands** using **Python (`pandas`, `numpy`, `matplotlib`, `seaborn`)**, **SQL (`SQLite`)**, and **Streamlit** to answer four core commercial questions:

1. **Catalog Concentration:** Which product categories and sub-categories dominate Flipkart's listing mix?
2. **Pricing & Discount Strategy:** How do markdown depths vary across categories and price tiers?
3. **Flipkart Advantage Impact:** Do Flipkart Advantage listings command stronger pricing power and higher customer review engagement than standard listings?
4. **Catalog Data Quality:** Where are the biggest metadata gaps (missing brands, unrated SKUs) that hurt search discoverability and conversion?

---

## Executive KPI Snapshot (20,000 Products)

| Metric | Verified Value |
| --- | --- |
| Total Product Listings Analyzed | **20,000 SKUs** (19,922 valid priced; 78 missing/invalid) |
| Unique Primary Categories / Known Brands | **265 categories** / **3,499 brands** |
| Top 3 Categories Share of Catalog | **54.78%** (Clothing 30.99%, Jewellery 17.66%, Footwear 6.14%) |
| Median Retail vs. Discounted Price | **₹1,040** → **₹550** (Mean: ₹2,979 → ₹1,973) |
| Average / Median Discount Depth | **40.52%** mean / **45.00%** median |
| Deep Markdowns (≥ 70% Off) | **1,963 SKUs (9.85%)** |
| Flipkart Advantage Listings | **785 SKUs (3.92%)** |
| Customer Rating Coverage / Mean Rating | **9.24% (1,849 SKUs)** / **3.81 / 5.0** |
| Missing Brand Metadata | **5,864 SKUs (29.32%)** |

---

## Key Analytical Findings & Visuals

### 1. Catalog Concentration: Fashion & Accessories Drive Over Half the Catalog
Clothing (`6,198 SKUs`, 30.99%), Jewellery (`3,531 SKUs`, 17.66%), and Footwear (`1,227 SKUs`, 6.14%) account for **54.78%** of total listings. Within Clothing, **Women's Clothing** (`3,901 SKUs`, 50.50% avg discount) has more than double the listing volume of **Men's Clothing** (`1,773 SKUs`, 35.72% avg discount).

![Top 12 Flipkart Categories](charts/01_top_categories_catalog_share.png)

### 2. Discount Depth Varies Sharply by Category
While the catalog-wide average discount is **40.52%**, **Automotive (54.65%)** and **Mobiles & Accessories (50.99%)** rely heavily on deep promotional markdowns. In contrast, **Beauty & Personal Care (19.83%)** and **Watches (20.17%)** maintain much tighter price discipline.

![Discount Distribution by Category](charts/02_discount_distribution_by_category.png)

### 3. Price Tier Segmentation: High-Volume Mass Market vs. High-Rating Luxury
Over **90.44%** of priced products fall into **Budget (< ₹500: 47.11%)** and **Mid-Range (₹500–₹1,999: 43.33%)**. As price tier increases, average discount falls monotonically (**46.46% → 37.93% → 23.32% → 22.61%**) while average customer rating rises monotonically (**3.77 → 3.82 → 4.01 → 4.11**).

![Price Tier and Discount Strategy](charts/03_price_tier_and_discount_strategy.png)

### 4. Flipkart Advantage Badge Delivers Stronger Pricing Power & 4.8x Review Coverage
Flipkart Advantage products (`785 SKUs`, 3.92%) average **28.09% discount** compared to **41.02%** for standard listings (**12.93 percentage points less discounting**), while achieving **38.98% customer rating coverage** versus only **8.03%** for standard listings.

![Flipkart Advantage Comparison](charts/04_fk_advantage_comparison.png)

### 5. Customer Ratings & Brand Landscape
Customer ratings average **3.81 / 5.0** across rated items and stay relatively stable across discount bands (3.73–3.87), indicating that deep discounts alone do not predict poor quality—though **90.76% of SKUs have no ratings yet** (with Automotive at just 2.37% coverage vs. Computers at 30.45%).

![Rating vs Discount Analysis](charts/05_rating_vs_discount_analysis.png)

![Top 15 Brands Analysis](charts/06_top_brands_analysis.png)

---

## Actionable Business Recommendations
1. **Expand Flipkart Advantage Onboarding in High-Volume Categories:** Advantage listings retain ~13 percentage points more margin (lower discounting) and generate nearly 5x higher review coverage. Onboarding top-selling Clothing and Accessories sellers can protect margins while boosting buyer trust.
2. **Launch Targeted Post-Delivery Review Campaigns:** With **90.76%** of SKUs unrated—especially in Mobiles & Accessories (3.73% rated) and Automotive (2.37% rated)—automated post-delivery review nudges can resolve cold-start conversion friction.
3. **Enforce Brand Taxonomy Governance:** **29.32% of listings (5,864 SKUs)** lack brand attribution, and generic labels (e.g., `"Regular"`, `"Slim"`, `"Black"`) appear in the brand field for Clothing. Mandatory brand validation at seller ingestion will improve search filters and merchandising analytics.
4. **Audit Extreme Markdowns (≥ 70% Off):** Nearly **1 in 10 products (1,963 SKUs)** are discounted by 70% or more—concentrated in Clothing (730) and Jewellery (468). Flagging inflated anchor MRPs protects platform price credibility.

---

## How to Run Locally

```bash
pip install -r requirements.txt

# Launch the interactive Streamlit dashboard
streamlit run app.py

# (Optional) Re-run the ETL, SQLite queries, and chart generation pipeline
python scripts/clean_and_analyze.py
```

## Data Source
Public Flipkart E-Commerce Product Catalog Dataset (20,000 pre-crawled product listings originally published by PromptCloud on Kaggle).
