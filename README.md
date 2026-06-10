# 📊 E-Commerce Sales & Marketing Analytics

> **End-to-end data analytics project** — from raw transactional CSV data to actionable business insights using Python, Pandas, Matplotlib, and Seaborn.

---

## 🎯 Project Overview

This project analyzes **8 months of e-commerce order data** (Jan–Aug 2024) to uncover revenue patterns, evaluate marketing channel performance, understand customer behavior by region, and identify which product categories drive the most value.

The goal: transform raw, unprocessed data into **clear, decision-ready insights** a business team can act on immediately.

---

## 📁 Project Structure

```
ecommerce-analytics/
│
├── data/
│   └── ecommerce_data.csv       # Raw order dataset (120 records)
│
├── outputs/
│   ├── 01_monthly_revenue.png         # Revenue trend over time
│   ├── 02_channel_revenue.png         # Marketing channel performance
│   ├── 03_category_revenue.png        # Product category breakdown
│   ├── 04_regional_breakdown.png      # Geographic revenue share
│   └── 05_heatmap_category_device.png # Category × Device heatmap
│
├── analysis.py                  # Main analytics script
├── requirements.txt             # Python dependencies
└── README.md
```

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| **Python 3.x** | Core programming language |
| **Pandas** | Data ingestion, cleaning, transformation |
| **Matplotlib** | Custom data visualizations |
| **Seaborn** | Statistical heatmaps |

---

## 📈 Key Insights Uncovered

| Insight | Finding |
|---|---|
| 🏆 Top Marketing Channel | **Organic Search** drove the highest revenue |
| 🛍️ Best Product Category | **Electronics** led all categories |
| 🌎 Top Region | **Northeast** contributed the most revenue |
| 📱 Mobile vs Desktop | **47% of revenue** came from mobile devices |
| 💡 Discount Effect | Higher discounts correlated with significantly larger order values |
| 📅 Peak Month | **January 2024** was the strongest revenue month |

---

## 📊 Visualizations

### 1. Monthly Revenue Trend
Tracks revenue performance month-over-month to identify seasonality and growth patterns.

### 2. Marketing Channel Performance
Compares revenue generated across Organic Search, Paid Search, Paid Social, Email, and Influencer channels.

### 3. Product Category Breakdown
Ranks all product categories by total revenue to guide inventory and marketing investment decisions.

### 4. Regional Revenue Distribution
Pie chart showing how revenue splits across Northeast, South, West, and Midwest regions.

### 5. Category × Device Heatmap
Reveals which product categories perform strongest on Mobile vs Desktop — critical for UX and ad targeting decisions.

---

## ⚙️ How to Run

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/ecommerce-analytics.git
cd ecommerce-analytics

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the analysis
python analysis.py

# 4. Find all charts in the /outputs folder
```

---

## 📌 Business Value

This analysis answers real questions a data-driven business needs to answer:

- **Which marketing channel gives the best return?** → Prioritize budget allocation
- **Which regions are underperforming?** → Target growth opportunities
- **Are discounts cannibalizing margins?** → Optimize pricing strategy
- **Should we optimize for mobile UX?** → 47% of revenue says yes

---

## 👤 Author

**Tanvirul Islam** — Data Analyst  
Specializing in end-to-end analytics: SQL · Python · Power BI · Tableau · Excel  
📍 Fort Lauderdale, FL

> *"Data is only as valuable as the decisions it enables."*

---

## 📄 License

MIT License — free to use, fork, and build on.
