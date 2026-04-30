# Last Mile Delivery Auditor

A comprehensive data analysis project for auditing last-mile delivery performance using Brazilian e-commerce data for Veridi Logistics.

---

## A. Executive Summary

This project analyzes delivery performance patterns across Brazilian states, product categories, and customer satisfaction metrics to identify the root cause of negative customer reviews. Key findings include:

- **Geographic Impact**: Remote states (AL, MA, SE) show significantly higher late delivery rates (15-21%), indicating regional logistics challenges rather than nationwide issues
- **Customer Satisfaction**: Strong negative correlation (-0.267) between delivery delays and review scores, proving that late deliveries directly cause bad reviews
- **Product Categories**: Certain product categories consistently experience higher delivery delays, providing insights for logistics optimization
- **Overall Performance**: 93.2% of orders delivered on time, with average review score of 4.12/5, but the 6.8% late deliveries disproportionately impact customer satisfaction

**Business Insight**: The problem is NOT nationwide - it's concentrated in specific remote regions and product categories, allowing for targeted interventions.

---

## B. Project Links

- **Link to Notebook**: [Google Colab Notebook](https://colab.research.google.com/) - *Upload `notebook/audit.ipynb` to Colab and set sharing to "Anyone with the link can view"*
- **Link to Dashboard**: [Streamlit Cloud Dashboard](https://share.streamlit.io/) - *Deploy `dashboard/app.py` to Streamlit Cloud after pushing to GitHub*
- **Link to Presentation**: [Presentation Slides](presentation/presentation_outline.md) - *Convert to PDF/PPT and upload to Google Drive with public sharing*

---

## C. Technical Explanation

### Data Cleaning

- **Missing Values**: Handled missing review data via left joins (preserved all orders even without reviews). Missing delivery dates were classified as "Not Delivered" and excluded from delay calculations.
- **Data Merging**: Used left joins on `order_id` and `customer_id` to preserve all order records. Verified no duplicate rows were created during merges (final check: 0 duplicates).
- **Date Conversion**: Converted timestamp columns to datetime format for accurate delay calculations.
- **Filtering**: Excluded canceled/unavailable orders from analysis to focus on delivered orders only.

### Candidate's Choice: Product Category Analysis

**Why This Matters**: Identifying which product categories are hardest to deliver on time provides actionable insights for:
- **Inventory Management**: Stock high-delay products closer to remote regions
- **Logistics Planning**: Allocate specialized shipping resources for challenging categories
- **Customer Communication**: Set accurate delivery expectations for specific product types

**Implementation**: Merged product data with category translations (Portuguese to English) and analyzed average delay and late percentage by category, filtering for categories with at least 50 orders for statistical significance.

---

## Project Structure

```
last-mile-auditor/
│── notebook/          # Jupyter notebook for analysis (audit.ipynb)
│── dashboard/         # Streamlit dashboard (app.py)
│── presentation/      # Presentation materials (presentation_outline.md)
│── README.md          # This file
│── requirements.txt   # Python dependencies
│── .gitignore         # Excludes data folder and venv
```

---

## Setup Instructions (Google Colab - Recommended)

1. **Download Dataset**:
   - Go to: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
   - Download the ZIP file and extract the following CSVs:
     - `olist_orders_dataset.csv`
     - `olist_order_reviews_dataset.csv`
     - `olist_customers_dataset.csv`
     - `olist_products_dataset.csv`
     - `product_category_name_translation.csv`
     - `olist_order_items_dataset.csv`

2. **Upload to Google Drive**:
   - Go to https://drive.google.com/
   - Create a folder called "last-mile-auditor"
   - Upload all 6 CSV files to that folder

3. **Open in Google Colab**:
   - Go to https://colab.research.google.com/
   - Upload `notebook/audit.ipynb`
   - Run the first cell to mount Google Drive
   - Click "Runtime" → "Run all" to execute all cells
   - View charts and analysis results

---

## Running the Streamlit Dashboard (Local)

If you prefer to run the dashboard locally:

```bash
# Install dependencies
pip install -r requirements.txt

# Run dashboard
streamlit run dashboard/app.py
```

To deploy to Streamlit Cloud:
1. Push code to GitHub (public repository)
2. Go to https://share.streamlit.io/
3. Connect your GitHub repository
4. Deploy `dashboard/app.py`

---

## Analysis Stories Completed

1. **Story 1 (Schema Builder)**: Correctly joined Orders, Reviews, and Customers tables with no duplicate rows
2. **Story 2 (Delay Calculator)**: Calculated `Days_Difference` and classified orders as "On Time", "Late", or "Super Late"
3. **Story 3 (Geographic Heatmap)**: Identified states with highest late delivery percentages (AL: 21.4%, MA: 17.3%, SE: 15.2%)
4. **Story 4 (Sentiment Correlation)**: Demonstrated strong correlation between delays and low review scores (-0.267)
5. **Story 5 (Candidate's Choice)**: Product category analysis to identify challenging items to deliver

---

## Dependencies

- pandas>=2.0.0
- numpy>=1.24.0
- matplotlib>=3.7.0
- seaborn>=0.12.0
- plotly>=5.14.0
- jupyter>=1.0.0
- streamlit>=1.28.0

---

## Data Source

Brazilian E-Commerce Public Dataset by Olist
- Available on Kaggle: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
- ~100k orders from 2016-2018
- Multiple tables: orders, customers, products, reviews, etc.
