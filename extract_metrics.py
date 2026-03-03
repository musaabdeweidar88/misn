import pandas as pd

def analyze_scenario(name):
    df = pd.read_csv(f"strategic_scenario_{name}.csv")

    max_oil = df['Oil_Price'].max()
    max_supply_chain = df['Supply_Chain_Index'].max()

    global_gdp_change = ((df['Global_GDP'].iloc[-1] - df['Global_GDP'].iloc[0]) / df['Global_GDP'].iloc[0]) * 100
    egypt_gdp_change = ((df['Egypt_GDP'].iloc[-1] - df['Egypt_GDP'].iloc[0]) / df['Egypt_GDP'].iloc[0]) * 100
    gulf_gdp_change = ((df['Gulf_GDP'].iloc[-1] - df['Gulf_GDP'].iloc[0]) / df['Gulf_GDP'].iloc[0]) * 100

    peak_egypt_inf = df['Egypt_Inflation'].max() * 100
    total_suez_lost = (800 * 24) - df['Egypt_Suez_Revenue'].sum() # Assuming 800 * 24 = 19,200 baseline total

    print(f"--- {name.upper()} CLOSURE ---")
    print(f"Max Oil Price: ${max_oil:.2f}")
    print(f"Peak Supply Chain Index (Base 100): {max_supply_chain:.2f}")
    print(f"Global GDP Change: {global_gdp_change:.2f}%")
    print(f"Gulf GDP Change: {gulf_gdp_change:.2f}%")
    print(f"Egypt GDP Change: {egypt_gdp_change:.2f}%")
    print(f"Peak Egypt Inflation: {peak_egypt_inf:.2f}%")
    print(f"Total Suez Canal Revenues Lost (Est. Millions USD over 2 years): ${total_suez_lost:.2f}")
    print()

analyze_scenario("baseline")
analyze_scenario("short")
analyze_scenario("medium")
analyze_scenario("long")
