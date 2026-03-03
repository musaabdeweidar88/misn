import pandas as pd

print("Analyzing Scenarios...")
df_base = pd.read_csv("scenario_short.csv") # Assuming no disruption at the beginning is base case, actually we can just load the long and short.
df_long = pd.read_csv("scenario_long.csv")
df_short = pd.read_csv("scenario_short.csv")

def analyze(df, name):
    max_oil = df['Oil_Price'].max()
    max_gold = df['Gold_Price'].max()
    max_inf = df['Inflation'].max()
    final_gdp = df['Global_GDP'].iloc[-1]
    base_gdp = df['Global_GDP'].iloc[0]
    gdp_change = ((final_gdp - base_gdp) / base_gdp) * 100
    print(f"--- {name} ---")
    print(f"Max Oil Price: ${max_oil:.2f}")
    print(f"Max Gold Price: ${max_gold:.2f}")
    print(f"Peak Inflation: {max_inf * 100:.2f}%")
    print(f"GDP Change over 24 months: {gdp_change:.2f}%")
    print()

analyze(df_short, "Short Term Closure (3 Months)")
analyze(df_long, "Long Term Closure (12 Months)")
