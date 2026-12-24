# E-Commerce Customer Retention & Revenue Analysis

## Project Overview

An end-to-end e-commerce data analytics project focused on understanding customer behaviour, retention patterns, sales performance, and product category trends.

The project uses SQL for data analysis and Power BI to develop an interactive dashboard that converts raw e-commerce data into meaningful business insights.

## Project Objectives

- Analyse customer purchasing behaviour and order patterns.
- Identify new and repeat customers.
- Measure customer retention and repeat purchase rates.
- Evaluate revenue and order performance.
- Identify high-value customers and top-performing product categories.
- Present key business metrics through interactive dashboards.

## Tools & Technologies

- **MySQL:** Data querying, joins, aggregations and business analysis.
- **Power BI:** Interactive dashboards and data visualisation.
- **DAX:** Measures and calculated metrics.
- **Excel:** Data inspection and supporting analysis.

## SQL Analysis

### Customer Analysis

- Identified customers' first purchases and subsequent orders.
- Calculated 90-day repeat customer retention.
- Analysed the monthly percentage of repeat customers.
- Identified customers who placed orders in at least three different months.
- Identified the customer with the highest number of orders.
- Calculated the average number of orders per customer.
- Identified customers whose total spending was above average.

### Sales & Order Analysis

- Identified the top three customers by total spending.
- Calculated monthly Average Order Value (AOV).
- Identified the month with the highest AOV.
- Identified the month with the highest number of orders.
- Identified the product category generating the highest revenue.

## Power BI Dashboard

Developed a three-page interactive dashboard to analyse overall business performance and customer behaviour.

### Page 1: Executive Overview

- Total Revenue
- Total Customers
- Total Orders
- Average Order Value
- Repeat Customers
- Repeat Customer Rate
- Monthly Revenue Trend
- Revenue by State
- Top Product Categories by Revenue
- Customer Purchase Distribution

### Page 2: Customer Retention & Behaviour Analysis

- Repeat Customer Rate by State
- Monthly One-time vs Repeat Customers
- Customer retention KPIs
- Key customer insights and retention opportunities

### Page 3: Customer Analysis

- Total Customers and Repeat Customer Rate
- Average Monthly Revenue per Customer
- Top 10 Customers by Revenue
- Monthly Customer Summary
- Monthly New vs Repeat Customers
- Year and Month slicers for interactive analysis

## Key DAX Measures

Created DAX measures to calculate:

- Total Customers
- Total Orders
- Total Revenue
- Average Order Value
- Repeat Customers
- One-time Customers
- New Customers
- Repeat Customer Rate
- Revenue per Customer

## SQL Concepts Practiced

- SELECT, WHERE and ORDER BY
- INNER JOIN and other JOIN operations
- GROUP BY and HAVING
- COUNT(), COUNT(DISTINCT), SUM(), AVG() and MIN()
- DATE_FORMAT() and DATEDIFF()
- Subqueries and nested aggregations
- CROSS JOIN
- Customer-level and monthly aggregations

## Dataset Tables

The analysis uses the following e-commerce tables:

- customers
- orders
- order_items
- products
- order_payments
- sellers

## Key Dashboard Observations

- The dashboard reports approximately 96K customers and 99K orders.
- The repeat customer rate is approximately 3.03%.
- State-wise repeat customer rates are highest in SP (3.12%) and RS (3.07%).
- The dashboard highlights customer concentration, monthly purchasing patterns and product category performance.

## Project Structure

```text
customer-retention-revenue-analytics/
│
├── README.md
├── sql/
│   ├── customer_analysis.sql
│   ├── sales_analysis.sql
│   └── other_analysis_scripts.sql
│
├── powerbi/
│   └── Customer_Retention_Analysis.pbix
│
└── screenshots/
    ├── executive_overview.png
    ├── customer_retention_analysis.png
    └── customer_analysis.png