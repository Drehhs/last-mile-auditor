# Last Mile Delivery Audit - Presentation Outline

## Slide 1: Title Slide
- **Title**: Last Mile Delivery Performance Analysis
- **Subtitle**: Brazilian E-Commerce Data Insights
- **Date**: [Current Date]

## Slide 2: Problem Statement
- **Challenge**: Understanding delivery performance in Brazilian e-commerce
- **Key Questions**:
  - Which geographic regions have the highest delivery delays?
  - How do delivery delays impact customer satisfaction?
  - Which product categories are hardest to deliver on time?
- **Business Impact**: Late deliveries affect customer retention and brand reputation

## Slide 3: Data Overview
- **Source**: Brazilian E-Commerce Public Dataset by Olist (Kaggle)
- **Dataset Size**: ~100k orders
- **Key Tables Used**:
  - Orders (99,441 records)
  - Reviews (99,224 records)
  - Customers (99,441 records)
  - Products (32,951 records)
  - Order Items (112,650 records)

## Slide 4: Methodology
- **Data Merging**: Left joins on order_id and customer_id
- **Delay Calculation**: Delivered date - Estimated delivery date
- **Classification**:
  - On Time: ≤ 0 days
  - Late: 1-5 days
  - Super Late: > 5 days
- **Analysis Focus**: Delivered orders only

## Slide 5: Key Finding 1 - Geographic Impact
- **Insight**: Remote states show significantly higher late delivery rates
- **Top 5 States by Late %**:
  - AL (Alagoas): 21.4%
  - MA (Maranhão): 17.3%
  - SE (Sergipe): 15.2%
  - PI (Piauí): 13.8%
  - CE (Ceará): 13.8%
- **Visualization**: Bar chart of late delivery % by state

## Slide 6: Key Finding 2 - Customer Satisfaction Correlation
- **Insight**: Strong negative correlation between delivery delays and review scores
- **Correlation**: -0.267 (statistically significant)
- **Average Review Scores by Status**:
  - On Time: 4.29/5
  - Late: 2.99/5
  - Super Late: 1.74/5
- **Business Implication**: Each day of delay significantly impacts customer satisfaction

## Slide 7: Key Finding 3 - Product Category Analysis (Candidate's Choice)
- **Insight**: Certain product categories consistently experience higher delays
- **Challenging Categories**: [Top categories from analysis]
- **Recommendation**: Review logistics for high-delay product categories
- **Visualization**: Average delay by product category

## Slide 8: Overall Performance Metrics
- **Total Orders Analyzed**: 97,007 delivered orders
- **On Time Rate**: 93.2%
- **Late Rate**: 6.8%
- **Average Review Score**: 4.12/5
- **Average Delivery Performance**: 11.9 days early (on average)

## Slide 9: Recommendations
1. **Geographic Focus**: Prioritize logistics improvements in high-delay states (AL, MA, SE)
2. **Communication**: Proactively notify customers in remote regions about potential delays
3. **Product-Specific Strategy**: Review and optimize delivery processes for challenging product categories
4. **Customer Experience**: Implement compensation or incentives for late deliveries
5. **Forecasting**: Improve delivery time estimates for remote regions

## Slide 10: Next Steps
- **Dashboard**: Interactive Streamlit dashboard for ongoing monitoring
- **Deep Dive**: Analyze specific logistics partners and shipping methods
- **Predictive Model**: Build ML model to predict delivery delays
- **A/B Testing**: Test interventions in high-delay regions

## Slide 11: Thank You
- **Questions?**
- **Contact**: [Your Information]
- **Links**:
  - Notebook: [Link to notebook]
  - Dashboard: [Link to dashboard]
  - GitHub: [Link to repository]
