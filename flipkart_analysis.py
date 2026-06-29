"""
Flipkart Product Price Analysis
================================
Exploratory Data Analysis of Flipkart's e-commerce product catalog
covering pricing strategies, discount patterns, brand dominance,
and category-wise product distribution.

Skills: Python, Pandas, Matplotlib, Seaborn, EDA
"""

import os, re, json
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns

# ── Styling ──────────────────────────────────────────────────────────
sns.set_theme(style="whitegrid")
plt.rcParams.update({
    'font.family': 'sans-serif',
    'font.sans-serif': ['DejaVu Sans', 'Arial'],
    'figure.titlesize': 16,
    'axes.titlesize': 14,
    'axes.labelsize': 12,
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,
})

FK_BLUE    = "#2874F0"
FK_YELLOW  = "#FF9F00"
FK_GREEN   = "#10B981"
FK_RED     = "#EF4444"
DARK_BG    = "#111827"
PALETTE    = [FK_BLUE, FK_YELLOW, FK_GREEN, FK_RED, "#8B5CF6", "#EC4899"]

BASE   = '/var/www/vhosts/Akshay_Self/Data_Analyst_Project/flipkart-analysis'
PLOTS  = os.path.join(BASE, 'plots')
os.makedirs(PLOTS, exist_ok=True)

# ── 1. Load & Clean Data ────────────────────────────────────────────
print("Loading Flipkart data …")
df = pd.read_csv(os.path.join(BASE, 'flipkart_com-ecommerce_sample.csv'))
print(f"Raw dataset: {df.shape[0]:,} products × {df.shape[1]} columns")

# Clean prices
df['retail_price']     = pd.to_numeric(df['retail_price'], errors='coerce')
df['discounted_price'] = pd.to_numeric(df['discounted_price'], errors='coerce')
df = df.dropna(subset=['retail_price', 'discounted_price'])

# Discount %
df['discount_pct'] = ((df['retail_price'] - df['discounted_price']) / df['retail_price'] * 100).round(2)
df['discount_pct'] = df['discount_pct'].clip(0, 100)

# Parse primary category
def parse_category(tree):
    if pd.isna(tree):
        return "Unknown"
    try:
        parsed = json.loads(tree)
        if isinstance(parsed, list) and parsed:
            parts = [p.strip() for p in parsed[0].split('>>')]
            return parts[0].strip() if parts else "Unknown"
    except Exception:
        match = re.search(r'["\']([^>"\']+)>>', str(tree))
        return match.group(1).strip() if match else "Unknown"
    return "Unknown"

df['category'] = df['product_category_tree'].apply(parse_category)

# Clean ratings
def clean_rating(val):
    if pd.isna(val): return np.nan
    s = str(val).strip()
    if s == 'No rating available': return np.nan
    try: return float(s)
    except: return np.nan

df['rating'] = df['product_rating'].apply(clean_rating)

# Keep categories with ≥10 products
cat_counts = df['category'].value_counts()
major_cats = cat_counts[cat_counts >= 10].index
df = df[df['category'].isin(major_cats)].copy()

total_products = len(df)
print(f"Cleaned dataset: {total_products:,} products across {len(major_cats)} categories")

# ── 2. Category Distribution ────────────────────────────────────────
top_cats = df['category'].value_counts().head(12)

plt.figure(figsize=(12, 7))
ax = top_cats.sort_values().plot(kind='barh', color=FK_BLUE, edgecolor='none', width=0.7)
ax.set_facecolor(DARK_BG)
plt.gcf().set_facecolor(DARK_BG)
ax.tick_params(colors='white')
ax.xaxis.label.set_color('white')
ax.yaxis.label.set_color('white')
ax.spines[:].set_color('#374151')
for i, val in enumerate(top_cats.sort_values().values):
    ax.text(val + 20, i, f'{val:,}', va='center', fontsize=10, fontweight='bold', color='white')
plt.title('Top 12 Product Categories on Flipkart', color='white', fontweight='bold', pad=15)
plt.xlabel('Number of Products')
plt.tight_layout()
plt.savefig(os.path.join(PLOTS, '01_category_distribution.png'), dpi=150, facecolor=DARK_BG)
plt.close()
print("✓ Plot 1: Category distribution")

# ── 3. Discount Distribution ────────────────────────────────────────
plt.figure(figsize=(12, 5))
ax = plt.gca()
ax.set_facecolor(DARK_BG)
plt.gcf().set_facecolor(DARK_BG)
sns.histplot(df['discount_pct'], bins=20, color=FK_YELLOW, kde=True, edgecolor='none', alpha=0.8, ax=ax)
ax.axvline(df['discount_pct'].median(), color=FK_RED, linestyle='--', linewidth=2,
           label=f"Median Discount: {df['discount_pct'].median():.0f}%")
ax.tick_params(colors='white')
ax.xaxis.label.set_color('white')
ax.yaxis.label.set_color('white')
ax.spines[:].set_color('#374151')
ax.legend(facecolor=DARK_BG, edgecolor='#374151', labelcolor='white')
plt.title('Distribution of Discount Percentage Across All Products', color='white', fontweight='bold', pad=15)
plt.xlabel('Discount (%)')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig(os.path.join(PLOTS, '02_discount_distribution.png'), dpi=150, facecolor=DARK_BG)
plt.close()
print("✓ Plot 2: Discount distribution")

# ── 4. Average Discount by Category ─────────────────────────────────
cat_discount = df.groupby('category')['discount_pct'].mean().sort_values(ascending=True)
# Take top 12 for readability
cat_discount_top = cat_discount.tail(12)

plt.figure(figsize=(12, 7))
ax = cat_discount_top.plot(kind='barh', color=FK_GREEN, edgecolor='none', width=0.7)
ax.set_facecolor(DARK_BG)
plt.gcf().set_facecolor(DARK_BG)
ax.tick_params(colors='white')
ax.xaxis.label.set_color('white')
ax.yaxis.label.set_color('white')
ax.spines[:].set_color('#374151')
for i, val in enumerate(cat_discount_top.values):
    ax.text(val + 0.3, i, f'{val:.1f}%', va='center', fontsize=10, fontweight='bold', color='white')
plt.title('Highest Average Discount Categories', color='white', fontweight='bold', pad=15)
plt.xlabel('Average Discount (%)')
plt.tight_layout()
plt.savefig(os.path.join(PLOTS, '03_discount_by_category.png'), dpi=150, facecolor=DARK_BG)
plt.close()
print("✓ Plot 3: Discount by category")

# ── 5. Price Range Distribution (Box Plot) ──────────────────────────
top_5_cats = df['category'].value_counts().head(5).index.tolist()
df_top5 = df[df['category'].isin(top_5_cats) & (df['discounted_price'] <= 10000)]

plt.figure(figsize=(14, 6))
ax = plt.gca()
ax.set_facecolor(DARK_BG)
plt.gcf().set_facecolor(DARK_BG)
sns.boxplot(x='category', y='discounted_price', data=df_top5,
            palette=PALETTE[:5], width=0.6, fliersize=2, ax=ax)
ax.tick_params(colors='white')
ax.xaxis.label.set_color('white')
ax.yaxis.label.set_color('white')
ax.spines[:].set_color('#374151')
plt.title('Sale Price Range for Top 5 Categories (≤ ₹10,000)', color='white', fontweight='bold', pad=15)
plt.xlabel('Category')
plt.ylabel('Sale Price (₹)')
plt.xticks(rotation=15, ha='right')
plt.tight_layout()
plt.savefig(os.path.join(PLOTS, '04_price_boxplot.png'), dpi=150, facecolor=DARK_BG)
plt.close()
print("✓ Plot 4: Price range box plot")

# ── 6. Top 15 Brands ────────────────────────────────────────────────
top_brands = df['brand'].dropna().value_counts().head(15)

plt.figure(figsize=(12, 7))
ax = top_brands.sort_values().plot(kind='barh', color=FK_BLUE, edgecolor='none', width=0.7)
ax.set_facecolor(DARK_BG)
plt.gcf().set_facecolor(DARK_BG)
ax.tick_params(colors='white')
ax.xaxis.label.set_color('white')
ax.yaxis.label.set_color('white')
ax.spines[:].set_color('#374151')
for i, val in enumerate(top_brands.sort_values().values):
    ax.text(val + 5, i, str(val), va='center', fontsize=10, fontweight='bold', color='white')
plt.title('Top 15 Brands by Product Count', color='white', fontweight='bold', pad=15)
plt.xlabel('Number of Listed Products')
plt.tight_layout()
plt.savefig(os.path.join(PLOTS, '05_top_brands.png'), dpi=150, facecolor=DARK_BG)
plt.close()
print("✓ Plot 5: Top brands")

# ── 7. Rating Distribution ──────────────────────────────────────────
rated = df['rating'].dropna()
plt.figure(figsize=(10, 5))
ax = plt.gca()
ax.set_facecolor(DARK_BG)
plt.gcf().set_facecolor(DARK_BG)
sns.histplot(rated, bins=15, color=FK_YELLOW, kde=True, edgecolor='none', alpha=0.8, ax=ax)
ax.axvline(rated.mean(), color=FK_RED, linestyle='--', linewidth=2,
           label=f"Mean Rating: {rated.mean():.2f}")
ax.tick_params(colors='white')
ax.xaxis.label.set_color('white')
ax.yaxis.label.set_color('white')
ax.spines[:].set_color('#374151')
ax.legend(facecolor=DARK_BG, edgecolor='#374151', labelcolor='white')
plt.title('Distribution of Product Ratings', color='white', fontweight='bold', pad=15)
plt.xlabel('Rating (out of 5)')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig(os.path.join(PLOTS, '06_rating_distribution.png'), dpi=150, facecolor=DARK_BG)
plt.close()
print("✓ Plot 6: Rating distribution")

# ── 8. Discount vs Rating Scatter ────────────────────────────────────
scatter_df = df.dropna(subset=['rating'])
scatter_df = scatter_df[scatter_df['discount_pct'] > 0]

plt.figure(figsize=(10, 6))
ax = plt.gca()
ax.set_facecolor(DARK_BG)
plt.gcf().set_facecolor(DARK_BG)
ax.scatter(scatter_df['discount_pct'], scatter_df['rating'], alpha=0.15, s=15, color=FK_BLUE)
sns.regplot(x='discount_pct', y='rating', data=scatter_df, scatter=False,
            color=FK_YELLOW, line_kws={"linewidth": 2.5}, ax=ax)
ax.tick_params(colors='white')
ax.xaxis.label.set_color('white')
ax.yaxis.label.set_color('white')
ax.spines[:].set_color('#374151')
plt.title('Discount % vs Product Rating', color='white', fontweight='bold', pad=15)
plt.xlabel('Discount (%)')
plt.ylabel('Rating (out of 5)')
plt.tight_layout()
plt.savefig(os.path.join(PLOTS, '07_discount_vs_rating.png'), dpi=150, facecolor=DARK_BG)
plt.close()
print("✓ Plot 7: Discount vs rating")

# ── 9. Average Price by Category ─────────────────────────────────────
avg_price = df.groupby('category')['discounted_price'].mean().sort_values(ascending=True).tail(12)

plt.figure(figsize=(12, 7))
ax = avg_price.plot(kind='barh', color=FK_YELLOW, edgecolor='none', width=0.7)
ax.set_facecolor(DARK_BG)
plt.gcf().set_facecolor(DARK_BG)
ax.tick_params(colors='white')
ax.xaxis.label.set_color('white')
ax.yaxis.label.set_color('white')
ax.spines[:].set_color('#374151')
for i, val in enumerate(avg_price.values):
    ax.text(val + 50, i, f'₹{val:,.0f}', va='center', fontsize=10, fontweight='bold', color='white')
plt.title('Categories with Highest Average Sale Price', color='white', fontweight='bold', pad=15)
plt.xlabel('Average Sale Price (₹)')
plt.tight_layout()
plt.savefig(os.path.join(PLOTS, '08_avg_price_by_category.png'), dpi=150, facecolor=DARK_BG)
plt.close()
print("✓ Plot 8: Average price by category")

# ── Print Summary ────────────────────────────────────────────────────
print("\n" + "="*60)
print("FLIPKART ANALYSIS SUMMARY")
print("="*60)
print(f"Total Products Analyzed   : {total_products:,}")
print(f"Categories (major, ≥10)   : {len(major_cats)}")
print(f"Unique Brands             : {df['brand'].nunique():,}")
print(f"Average Discount %        : {df['discount_pct'].mean():.1f}%")
print(f"Median Discount %         : {df['discount_pct'].median():.0f}%")
print(f"Average Rating            : {rated.mean():.2f} / 5")
print(f"Top Category              : {top_cats.index[0]} ({top_cats.iloc[0]:,} products)")
print(f"Top Brand                 : {top_brands.index[0]} ({top_brands.iloc[0]} listings)")
print("="*60)
print(f"\n✅ All 8 plots saved to: {PLOTS}")
