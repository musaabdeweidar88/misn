# Deep insight formulation
data_points = {
    "Baseline": {"Max Oil Price": "$80.00", "Max Gold Price": "$2000.00", "Peak Inflation": "2.00%", "24-Month GDP Growth": "3.90%"},
    "Short (3M)": {"Max Oil Price": "$138.24", "Max Gold Price": "$2045.89", "Peak Inflation": "5.64%", "24-Month GDP Growth": "3.43%"},
    "Medium (6M)": {"Max Oil Price": "$238.88", "Max Gold Price": "$2228.23", "Peak Inflation": "11.93%", "24-Month GDP Growth": "1.68%"},
    "Long (12M)": {"Max Oil Price": "$713.29", "Max Gold Price": "$2798.44", "Peak Inflation": "17.00%", "24-Month GDP Growth": "-4.07%"}
}

# The analysis will inform the Arabic translation that we'll write in the final report.
print("Insights:")
print("1. A 3-month closure shows a shock, but economies largely recover. Oil hits ~138, Gold ~2045. GDP still grows.")
print("2. A 6-month closure starts doing structural damage. Oil hits ~238. Inflation spikes to almost 12%. Growth is halved compared to baseline.")
print("3. A 12-month closure is devastating. A global recession hits with -4% GDP contraction over 2 years. Oil shoots to ~713, and Gold near ~2800 as a major safe-haven. Inflation hits 17%.")
print("4. This indicates that while the world has bypass pipelines (like UAE Habshan-Fujairah), the loss of ~13.5M barrels/day is too much for existing buffers if the crisis extends beyond 3-4 months.")
