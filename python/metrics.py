"""
SaaS Metrics Dashboard Pipeline
Calculates and visualises key SaaS business metrics
Author: Ipshita Mukherjee
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import os

# ─── LOAD DATA ───
print("Loading subscription data...")
df = pd.read_csv('data/raw/subscriptions.csv')
print(f"Loaded {len(df)} subscriptions")

# ─── CALCULATE METRICS ───
print("\nCalculating SaaS metrics...")

active = df[df['status'] == 'active']
churned = df[df['status'] == 'churned']

# Core MRR metrics
total_mrr = active['mrr'].sum()
total_arr = total_mrr * 12
expansion_mrr = active['expansion_mrr'].sum()
contraction_mrr = active['contraction_mrr'].sum()
net_new_mrr = total_mrr + expansion_mrr - contraction_mrr
churned_mrr = churned['mrr'].sum()

# Customer metrics
active_customers = len(active)
churned_customers = len(churned)
total_customers = len(df)
churn_rate = round((churned_customers / total_customers) * 100, 1)

# NRR calculation
# NRR = (Beginning MRR + Expansion - Contraction - Churn) / Beginning MRR
beginning_mrr = total_mrr + churned_mrr
nrr = round(((beginning_mrr + expansion_mrr - contraction_mrr - churned_mrr) / beginning_mrr) * 100, 1)

# Plan breakdown
plan_metrics = active.groupby('plan').agg(
    customers=('customer_id', 'count'),
    total_mrr=('mrr', 'sum'),
    avg_mrr=('mrr', 'mean'),
    expansion=('expansion_mrr', 'sum')
).reset_index()

plan_metrics['arr'] = plan_metrics['total_mrr'] * 12
plan_metrics['mrr_percentage'] = round(plan_metrics['total_mrr'] / total_mrr * 100, 1)

# ─── PRINT RESULTS ───
print("\n" + "="*50)
print("SAAS METRICS DASHBOARD")
print("="*50)
print(f"Total MRR:          ${total_mrr:,.0f}")
print(f"Total ARR:          ${total_arr:,.0f}")
print(f"Expansion MRR:      ${expansion_mrr:,.0f}")
print(f"Contraction MRR:    ${contraction_mrr:,.0f}")
print(f"Churned MRR:        ${churned_mrr:,.0f}")
print(f"Net New MRR:        ${net_new_mrr:,.0f}")
print(f"Active Customers:   {active_customers}")
print(f"Churned Customers:  {churned_customers}")
print(f"Churn Rate:         {churn_rate}%")
print(f"NRR:                {nrr}%")
print("="*50)

print("\nPlan Breakdown:")
print(plan_metrics.to_string(index=False))

# ─── SAVE RESULTS ───
os.makedirs('outputs', exist_ok=True)
os.makedirs('outputs/reports', exist_ok=True)

summary = pd.DataFrame({
    'metric': ['Total MRR','Total ARR','Expansion MRR','Contraction MRR',
                'Churned MRR','Net New MRR','Active Customers',
                'Churned Customers','Churn Rate %','NRR %'],
    'value': [total_mrr, total_arr, expansion_mrr, contraction_mrr,
              churned_mrr, net_new_mrr, active_customers,
              churned_customers, churn_rate, nrr]
})
summary.to_csv('outputs/saas_metrics_summary.csv', index=False)
plan_metrics.to_csv('outputs/plan_breakdown.csv', index=False)
print("\nResults saved to outputs/")

# ─── VISUALISATIONS ───
print("\nGenerating dashboard charts...")

fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('SaaS Metrics Dashboard', fontsize=18, fontweight='bold', y=1.02)

colors = {'Enterprise': '#0F172A', 'Professional': '#4F46E5', 'Starter': '#06B6D4'}

# Chart 1 - MRR by Plan
plan_colors = [colors.get(p, '#94A3B8') for p in plan_metrics['plan']]
bars = axes[0,0].bar(plan_metrics['plan'], plan_metrics['total_mrr'], color=plan_colors)
axes[0,0].set_title('MRR by Plan', fontweight='bold')
axes[0,0].set_xlabel('Plan')
axes[0,0].set_ylabel('Monthly Recurring Revenue ($)')
axes[0,0].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, p: f'${x:,.0f}'))
for bar, pct in zip(bars, plan_metrics['mrr_percentage']):
    axes[0,0].text(bar.get_x() + bar.get_width()/2., bar.get_height(),
                   f'{pct}%', ha='center', va='bottom', fontweight='bold')

# Chart 2 - Customer distribution
axes[0,1].pie([active_customers, churned_customers],
              labels=['Active', 'Churned'],
              colors=['#1D9E75', '#E24B4A'],
              autopct='%1.1f%%',
              startangle=90)
axes[0,1].set_title(f'Customer Distribution\nChurn Rate: {churn_rate}%', fontweight='bold')

# Chart 3 - MRR Waterfall
waterfall_labels = ['Base MRR', 'Expansion', 'Contraction', 'Churn', 'Net MRR']
waterfall_values = [total_mrr, expansion_mrr, -contraction_mrr, -churned_mrr, net_new_mrr]
waterfall_colors = ['#4F46E5', '#1D9E75', '#EF9F27', '#E24B4A', '#0F172A']
axes[1,0].bar(waterfall_labels, waterfall_values, color=waterfall_colors)
axes[1,0].set_title('MRR Waterfall Analysis', fontweight='bold')
axes[1,0].set_ylabel('MRR ($)')
axes[1,0].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, p: f'${x:,.0f}'))
axes[1,0].axhline(y=0, color='black', linewidth=0.5)

# Chart 4 - Key metrics summary
metrics_names = ['NRR %', 'Churn Rate %', 'Avg MRR\n(hundreds)']
metrics_values = [nrr, churn_rate, round(active['mrr'].mean()/100, 1)]
metric_colors = ['#1D9E75', '#E24B4A', '#4F46E5']
axes[1,1].bar(metrics_names, metrics_values, color=metric_colors)
axes[1,1].set_title('Key Performance Indicators', fontweight='bold')
axes[1,1].set_ylabel('Value')
for i, (name, val) in enumerate(zip(metrics_names, metrics_values)):
    axes[1,1].text(i, val + 0.5, str(val), ha='center', fontweight='bold')

plt.tight_layout()
plt.savefig('outputs/reports/saas_dashboard.png', dpi=150, bbox_inches='tight')
print("Dashboard saved to outputs/reports/saas_dashboard.png")

print("\n✅ SaaS Metrics Pipeline Complete!")
print(f"Total ARR: ${total_arr:,.0f}")
print(f"NRR: {nrr}%")
print(f"Churn Rate: {churn_rate}%")
