import pandas as pd
import matplotlib.pyplot as plt

# Set up the figure for the infographic
fig = plt.figure(figsize=(16, 12))
fig.suptitle('Strategic Impact Analysis: Hormuz Strait Closure', fontsize=24, fontweight='bold')

# Load data
df_base = pd.read_csv("strategic_scenario_baseline.csv")
df_short = pd.read_csv("strategic_scenario_short.csv")
df_med = pd.read_csv("strategic_scenario_medium.csv")
df_long = pd.read_csv("strategic_scenario_long.csv")

months = df_base['Month']

# Plot 1: Oil Price
ax1 = plt.subplot(2, 2, 1)
ax1.plot(months, df_base['Oil_Price'], label='Baseline', linestyle='--')
ax1.plot(months, df_short['Oil_Price'], label='3 Months')
ax1.plot(months, df_med['Oil_Price'], label='6 Months')
ax1.plot(months, df_long['Oil_Price'], label='12 Months', color='red')
ax1.set_title('Global Oil Price Trajectory ($/barrel)', fontsize=14, fontweight='bold')
ax1.set_ylabel('Price (USD)')
ax1.grid(True, alpha=0.3)
ax1.legend()

# Plot 2: Supply Chain Disruption Index
ax2 = plt.subplot(2, 2, 2)
ax2.plot(months, df_base['Supply_Chain_Index'], label='Baseline', linestyle='--')
ax2.plot(months, df_short['Supply_Chain_Index'], label='3 Months')
ax2.plot(months, df_med['Supply_Chain_Index'], label='6 Months')
ax2.plot(months, df_long['Supply_Chain_Index'], label='12 Months', color='red')
ax2.set_title('Global Supply Chain Disruption Index (Base=100)', fontsize=14, fontweight='bold')
ax2.set_ylabel('Index Value')
ax2.grid(True, alpha=0.3)
ax2.legend()

# Plot 3: Regional GDP Impact (Egypt vs Gulf) for 6-Month Scenario
ax3 = plt.subplot(2, 2, 3)
base_egypt = df_med['Egypt_GDP'].iloc[0]
base_gulf = df_med['Gulf_GDP'].iloc[0]
ax3.plot(months, (df_med['Egypt_GDP'] / base_egypt - 1) * 100, label='Egypt GDP Impact', color='orange')
ax3.plot(months, (df_med['Gulf_GDP'] / base_gulf - 1) * 100, label='Gulf GDP Impact', color='purple')
ax3.set_title('Regional GDP Growth Impact (6-Month Closure)', fontsize=14, fontweight='bold')
ax3.set_ylabel('% Change from Start')
ax3.grid(True, alpha=0.3)
ax3.legend()

# Plot 4: Egypt Suez Canal & Inflation (12-Month Scenario)
ax4 = plt.subplot(2, 2, 4)
ax4_2 = ax4.twinx()
ax4.plot(months, df_long['Egypt_Suez_Revenue'], color='blue', label='Suez Monthly Revenue (USD M)')
ax4_2.plot(months, df_long['Egypt_Inflation'] * 100, color='red', linestyle=':', label='Egypt Inflation %')
ax4.set_title('Egypt: Suez Canal Revenue vs Inflation (12-Month Closure)', fontsize=14, fontweight='bold')
ax4.set_ylabel('Revenue (Millions USD)', color='blue')
ax4_2.set_ylabel('Inflation Rate (%)', color='red')
ax4.grid(True, alpha=0.3)

# Add legends to both axes for subplot 4
lines_1, labels_1 = ax4.get_legend_handles_labels()
lines_2, labels_2 = ax4_2.get_legend_handles_labels()
ax4.legend(lines_1 + lines_2, labels_1 + labels_2, loc='upper left')

plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.savefig('infographic.png', dpi=300)
print("Infographic generated and saved to infographic.png")
