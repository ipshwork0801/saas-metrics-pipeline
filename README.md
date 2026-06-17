# SaaS Metrics Dashboard Pipeline

A data pipeline that calculates and visualises key SaaS business metrics — MRR, ARR, NRR, Churn Rate, and Expansion Revenue.

## Business Context
Understanding SaaS metrics is critical for CS, Finance, and Product leaders. This pipeline automates the calculation of industry-standard metrics that drive renewal, expansion, and growth decisions.

## Metrics Calculated

| Metric | Value | Description |
|--------|-------|-------------|
| Total MRR | $82,500 | Monthly Recurring Revenue |
| Total ARR | $990,000 | Annual Recurring Revenue |
| NRR | 101.6% | Net Revenue Retention |
| Churn Rate | 30.0% | Customer Churn Rate |
| Expansion MRR | $11,500 | Revenue from upsells |

## Pipeline Architecture
Raw Subscription Data → Python Metrics Engine → SaaS KPI Dashboard → Visual Reports

## Key Insights
- NRR above 100% means expansion outpaces churn
- Enterprise plan drives highest MRR concentration
- Expansion MRR partially offsets customer churn impact

## Setup & Run
pip3 install -r requirements.txt
python3 python/metrics.py

## Tech Stack
Python, pandas, matplotlib, SQL

## Author
Ipshita Mukherjee — Senior Customer Success & Data Professional
