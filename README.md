# Last Mile Delivery Auditor

A comprehensive data analysis project for auditing last-mile delivery performance using Brazilian e-commerce data.

## Executive Summary

This project analyzes delivery performance patterns across Brazilian states, product categories, and customer satisfaction metrics. Key findings include:

- **Geographic Impact**: Remote states (AL, MA, SE) show significantly higher late delivery rates (15-21%)
- **Customer Satisfaction**: Strong negative correlation (-0.267) between delivery delays and review scores
- **Product Categories**: Certain product categories consistently experience higher delivery delays
- **Overall Performance**: 93.2% of orders delivered on time, with average review score of 4.12/5

## Project Structure

```
last-mile-auditor/
│── data/              # Raw and processed data (DO NOT upload to GitHub)
│── notebook/          # Jupyter notebooks for analysis
│── dashboard/         # Interactive Streamlit dashboard
│── presentation/      # Presentation materials
│── README.md          # This file
│── requirements.txt   # Python dependencies
```

## Links

- **Notebook**: `notebook/audit.ipynb` - Full analysis with 5 stories
- **Dashboard**: `dashboard/app.py` - Interactive Streamlit dashboard
- **Presentation**: `presentation/presentation_outline.md` - Slide deck outline

## Setup

1. Create and activate virtual environment:

Linux/Mac:
```bash
python -m venv venv
source venv/bin/activate
```

Windows:
```bash
python -m venv venv
venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Download dataset from Kaggle:
   - Go to: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
   - Download and extract to `data/` folder

## Running the Analysis

### Jupyter Notebook
```bash
jupyter notebook
```
Then open `notebook/audit.ipynb`

### Streamlit Dashboard
```bash
streamlit run dashboard/app.py
```

## Technical Details

### Data Merging Strategy
- Used left joins on `order_id` and `customer_id` to preserve all order records
- Verified no duplicate rows were created during merges
- Final dataset: 97,007 delivered orders

### Missing Values
- Some orders lack review data (handled via left join)
- Missing delivery dates classified as "Not Delivered"
- Product category translations applied where available

### Analysis Stories
1. **Story 1**: Data loading and correct merging
2. **Story 2**: Delay calculation and status classification
3. **Story 3**: Geographic analysis by state
4. **Story 4**: Sentiment analysis (delay vs review score)
5. **Story 5 (Candidate's Choice)**: Product category vs delay analysis

### Candidate's Choice Feature
Added analysis of product categories to identify which products are hardest to deliver on time. This provides actionable insights for logistics optimization and inventory management.

## Dependencies

- pandas>=2.0.0
- numpy>=1.24.0
- matplotlib>=3.7.0
- seaborn>=0.12.0
- plotly>=5.14.0
- jupyter>=1.0.0
- streamlit>=1.28.0

## Data Source

Brazilian E-Commerce Public Dataset by Olist
- Available on Kaggle: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
- ~100k orders from 2016-2018
- Multiple tables: orders, customers, products, reviews, etc.
