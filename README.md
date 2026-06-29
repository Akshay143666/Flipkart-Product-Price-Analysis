# Flipkart Product Price Analysis 🛍️

## 📌 Project Overview
This project analyzes **19,593 product listings** from Flipkart to understand pricing strategies, discount patterns, brand dominance, and category distribution. By examining retail vs. discounted prices, ratings, and category trends, we derive insights into the e-commerce dynamics of one of India's largest online retailers.

## 📊 Problem Statement
The objective is to explore the Flipkart product catalog and answer:
1. What is the distribution of product prices across different categories?
2. How significant are the discounts offered, and which categories offer the highest?
3. Is there a correlation between product discounts and their ratings?
4. Which brands dominate in terms of product variety?
5. What are the most and least expensive product categories?

## 🛠️ Skills & Tools
- **Language:** Python 🐍
- **Libraries:** Pandas, NumPy, Matplotlib, Seaborn
- **Concepts:** EDA, Data Cleaning, Price Trend Analysis, Feature Engineering

## 📂 Dataset
The dataset is sourced from Kaggle: [Flipkart Products](https://www.kaggle.com/datasets/PromptCloudHQ/flipkart-products)
- **Products:** 20,000 raw → 19,593 after cleaning
- **Categories:** 28 major categories (with ≥10 products each)
- **Brands:** 3,388 unique brands

---

## 🚀 Approach
1. **Data Cleaning:** Parsed price strings into numeric values, calculated discount percentages, extracted primary categories from nested category trees, and standardised product ratings.
2. **Category Analysis:** Grouped products by primary categories to compare average prices and discounts.
3. **Brand Benchmarking:** Identified top brands by listing count and their average pricing positions.
4. **Discount Analysis:** Calculated the percentage of discount and identified categories with the highest price drops.
5. **Visualization:** Created 8 professional-grade plots using dark-themed Matplotlib and Seaborn for portfolio presentation.

---

## 📈 Key Findings & Visualizations

### 1. Product Category Distribution
**Clothing** dominates the Flipkart catalog with **6,171 products**, followed by Jewellery and Footwear. This reflects Flipkart's strength in the fashion and lifestyle segment.

![Category Distribution](plots/01_category_distribution.png)

### 2. Discount Distribution
The average discount across all products is **40.6%** (Median: **45%**). The distribution peaks between 40–60%, showing aggressive discounting is a core part of Flipkart's pricing strategy.

![Discount Distribution](plots/02_discount_distribution.png)

### 3. Highest Average Discount Categories
Categories like Clothing and Fashion Accessories consistently offer the highest average discounts (50%+), while Electronics and Tools have lower discount margins.

![Discount by Category](plots/03_discount_by_category.png)

### 4. Sale Price Range for Top Categories
Box plots reveal significant price variation within each category. Clothing and Footwear are budget-friendly (mostly under ₹2,000), while Automotive accessories and Electronics show wider price spreads.

![Price Box Plot](plots/04_price_boxplot.png)

### 5. Top 15 Brands by Product Count
**Allure Auto** leads with **468 listings**, followed by other niche and mass-market brands. The brand landscape is highly fragmented with 3,388 brands competing.

![Top Brands](plots/05_top_brands.png)

### 6. Product Rating Distribution
The average product rating is **3.81 / 5**. Most products cluster between 3.5 and 4.5, indicating overall decent product satisfaction on the platform.

![Rating Distribution](plots/06_rating_distribution.png)

### 7. Discount % vs Product Rating
The scatter plot with regression line shows a **near-flat or slightly negative trend** — higher discounts do NOT lead to better ratings. This suggests quality concerns at extreme discounts.

![Discount vs Rating](plots/07_discount_vs_rating.png)

### 8. Categories with Highest Average Sale Price
Premium categories like **Computers, Home Appliances, and Electronics** command the highest average sale prices, while Clothing and Accessories remain affordable.

![Avg Price by Category](plots/08_avg_price_by_category.png)

---

## 🏁 Conclusion & Business Insights
1. **Discount is King:** With a median discount of 45%, aggressive pricing is Flipkart's primary strategy. Sellers must factor this into their margin calculations.
2. **Fashion Dominates:** Clothing + Jewellery + Footwear make up the majority of listings, confirming Flipkart's positioning as a fashion-first marketplace.
3. **Quality vs Discount Trade-off:** The near-flat correlation between discounts and ratings warns that deep discounts alone don't guarantee customer satisfaction. Product quality remains crucial.
4. **Fragmented Brand Landscape:** With 3,388 brands, the market is extremely fragmented — new entrants can still compete with niche differentiation.
