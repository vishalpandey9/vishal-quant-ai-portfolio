# Flipkart E-Commerce SQL Analytics Results

Executed against SQLite table `flipkart_products` (20,000 cleaned product records).

## Q1: Top 15 Primary Categories by Catalog Volume, Pricing, and Discount Depth

| primary_category | product_count | catalog_share_pct | avg_retail_price_inr | avg_discounted_price_inr | avg_discount_pct |
| --- | --- | --- | --- | --- | --- |
| Clothing | 6171 | 30.86 | 1369.22 | 714.36 | 45.07 |
| Jewellery | 3522 | 17.61 | 7662.52 | 5558.82 | 40.89 |
| Footwear | 1225 | 6.13 | 1744.17 | 1077.31 | 36.27 |
| Mobiles & Accessories | 1097 | 5.49 | 1810.09 | 957.37 | 50.99 |
| Automotive | 1010 | 5.05 | 2903.33 | 1189.15 | 54.65 |
| Home Decor & Festive Needs | 927 | 4.63 | 2770.84 | 1835.76 | 36.65 |
| Beauty and Personal Care | 709 | 3.54 | 848.58 | 593.92 | 19.83 |
| Home Furnishing | 700 | 3.5 | 1941.93 | 1234.25 | 37.22 |
| Kitchen & Dining | 645 | 3.23 | 914.72 | 566.96 | 43.77 |
| Computers | 573 | 2.87 | 3236.08 | 2084.44 | 43.47 |
| Watches | 528 | 2.64 | 2877.47 | 2567.9 | 20.17 |
| Baby Care | 481 | 2.4 | 1424.68 | 856.58 | 34.72 |
| Tools & Hardware | 387 | 1.94 | 1319.78 | 865.86 | 29.33 |
| Toys & School Supplies | 329 | 1.65 | 1277.58 | 963.96 | 27.74 |
| Pens & Stationery | 313 | 1.56 | 1126.15 | 762.41 | 27.65 |

## Q2: Price Tier Distribution & Average Discount Strategy

| price_tier | product_count | share_pct | avg_retail_price_inr | avg_discounted_price_inr | avg_discount_pct | avg_rating |
| --- | --- | --- | --- | --- | --- | --- |
| Budget (< ₹500) | 9385 | 47.11 | 745.7 | 338.6 | 46.46 | 3.77 |
| Mid-Range (₹500-₹1,999) | 8633 | 43.33 | 1842.66 | 993.67 | 37.93 | 3.82 |
| Premium (₹2,000-₹9,999) | 1079 | 5.42 | 5444.66 | 3883.42 | 23.32 | 4.01 |
| Luxury (₹10,000+) | 825 | 4.14 | 37055.57 | 28324.63 | 22.61 | 4.11 |

## Q3: Flipkart Advantage vs. Standard Listings Performance Comparison

| listing_type | product_count | share_pct | avg_retail_price_inr | avg_discounted_price_inr | avg_discount_pct | avg_product_rating | rating_coverage_pct |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Flipkart Advantage | 785 | 3.92 | 1774.16 | 1294.0 | 28.09 | 3.79 | 38.98 |
| Standard Listing | 19215 | 96.08 | 3027.52 | 2000.64 | 41.02 | 3.81 | 8.03 |

## Q4: Top 3 Brands per Top 5 Categories (Window Function: ROW_NUMBER)

| primary_category | brand_rank | brand | sku_count | avg_price_inr | avg_discount_pct |
| --- | --- | --- | --- | --- | --- |
| Automotive | 1 | Allure Auto | 469 | 1418.42 | 65.97 |
| Automotive | 2 | Speedwav | 134 | 637.54 | 47.52 |
| Automotive | 3 | AdroitZ | 46 | 231.57 | 54.77 |
| Clothing | 1 | Regular | 313 | 512.47 | 48.38 |
| Clothing | 2 | Slim | 288 | 1095.19 | 47.11 |
| Clothing | 3 | Black | 163 | 308.78 | 63.28 |
| Footwear | 1 | Katalogue | 13 | 1750.0 | 30.0 |
| Footwear | 2 | Oggo Deo | 12 | 1349.0 | 0.0 |
| Footwear | 3 | Foot Candy | 8 | 986.5 | 38.12 |
| Jewellery | 1 | Voylla | 295 | 608.35 | 23.71 |
| Jewellery | 2 | Karatcraft | 211 | 26696.2 | 28.2 |
| Jewellery | 3 | Radiant Bay | 132 | 27287.46 | 20.15 |
| Mobiles & Accessories | 1 | TheLostPuppy | 229 | 599.0 | 70.62 |
| Mobiles & Accessories | 2 | DailyObjects | 144 | 1685.0 | 15.71 |
| Mobiles & Accessories | 3 | Enthopia | 101 | 1625.69 | 43.84 |

## Q5: Discount Band vs. Customer Rating Analysis

| discount_band | total_products | rated_products | avg_rating | avg_discounted_price_inr |
| --- | --- | --- | --- | --- |
| No Discount (0%) | 2287 | 300 | 3.87 | 2525.54 |
| Low (1-20%) | 2307 | 218 | 3.79 | 3726.97 |
| Moderate (21-40%) | 3936 | 342 | 3.73 | 4291.74 |
| High (41-60%) | 6505 | 583 | 3.84 | 806.45 |
| Deep (61%+) | 4887 | 396 | 3.8 | 573.33 |

## Q6: Catalog Rating Coverage Audit by Top 10 Categories (Data Quality Insight)

| primary_category | total_skus | rated_skus | unrated_skus | rating_coverage_pct | avg_rating |
| --- | --- | --- | --- | --- | --- |
| Clothing | 6198 | 628 | 5570 | 10.13 | 3.78 |
| Jewellery | 3531 | 142 | 3389 | 4.02 | 4.07 |
| Footwear | 1227 | 161 | 1066 | 13.12 | 3.67 |
| Mobiles & Accessories | 1099 | 41 | 1058 | 3.73 | 3.76 |
| Automotive | 1012 | 24 | 988 | 2.37 | 3.67 |
| Home Decor & Festive Needs | 929 | 34 | 895 | 3.66 | 4.01 |
| Beauty and Personal Care | 710 | 109 | 601 | 15.35 | 3.47 |
| Home Furnishing | 700 | 36 | 664 | 5.14 | 3.95 |
| Kitchen & Dining | 647 | 63 | 584 | 9.74 | 4.38 |
| Computers | 578 | 176 | 402 | 30.45 | 3.88 |

## Q7: Deep Markdowns (>= 70% Discount) Concentration by Category

| primary_category | deep_discount_skus | avg_retail_price_inr | avg_sale_price_inr | avg_discount_pct |
| --- | --- | --- | --- | --- |
| Clothing | 730 | 1870.37 | 469.03 | 75.16 |
| Jewellery | 468 | 1758.55 | 402.32 | 76.11 |
| Mobiles & Accessories | 341 | 1886.71 | 498.75 | 73.47 |
| Automotive | 63 | 2007.87 | 475.73 | 75.35 |
| Watches | 44 | 1702.57 | 350.48 | 78.68 |
| Home Furnishing | 41 | 2025.12 | 514.51 | 73.29 |
| Home Decor & Festive Needs | 40 | 2614.2 | 613.05 | 75.46 |
| Footwear | 39 | 2016.92 | 498.85 | 74.77 |
| Pens & Stationery | 29 | 850.69 | 208.28 | 75.73 |
| Computers | 29 | 1497.21 | 343.28 | 77.21 |

## Q8: Top 15 Sub-Categories by Listing Volume and Median-Proxy Pricing

| primary_category | sub_category | sku_count | avg_sale_price_inr | avg_discount_pct |
| --- | --- | --- | --- | --- |
| Clothing | Women's Clothing | 3901 | 599.86 | 50.5 |
| Clothing | Men's Clothing | 1773 | 939.14 | 35.72 |
| Jewellery | Necklaces & Chains | 1606 | 413.0 | 42.72 |
| Automotive | Accessories & Spare parts | 925 | 1201.86 | 55.37 |
| Mobiles & Accessories | Tablet Accessories | 795 | 997.15 | 49.72 |
| Footwear | Women's Footwear | 781 | 1054.07 | 37.91 |
| Jewellery | Rings | 743 | 24038.48 | 25.84 |
| Jewellery | Bangles, Bracelets & Armlets | 724 | 942.49 | 52.56 |
| Watches | Wrist Watches | 523 | 2596.82 | 19.99 |
| Clothing | Kids' Clothing | 520 | 804.17 | 36.52 |
| Beauty and Personal Care | Fragrances | 391 | 344.92 | 15.73 |
| Tools & Hardware | Tools | 391 | 865.86 | 29.33 |
| Computers | Laptop Accessories | 343 | 888.04 | 49.32 |
| Footwear | Men's Footwear | 340 | 1306.27 | 32.46 |
| Mobiles & Accessories | Mobile Accessories | 304 | 853.59 | 54.32 |
