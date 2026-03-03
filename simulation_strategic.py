import pandas as pd
import numpy as np

class ProducerAgent:
    def __init__(self, region, capacity, is_hormuz_dependent, alternative_capacity=0):
        self.region = region
        self.capacity = capacity
        self.production = capacity
        self.is_hormuz_dependent = is_hormuz_dependent
        self.alternative_capacity = alternative_capacity # e.g., pipelines

    def step(self, hormuz_closed):
        if hormuz_closed and self.is_hormuz_dependent:
            # e.g., total capacity 20, alternative 6.5
            self.production = min(self.capacity, self.alternative_capacity)
        else:
            self.production = self.capacity

class RegionalEconomyAgent:
    """Models specific regional economies like Egypt or Gulf states."""
    def __init__(self, name, type_economy, base_gdp):
        self.name = name
        self.type_economy = type_economy # 'Egypt', 'Gulf_Exporter', 'Global_Importer'
        self.current_gdp = base_gdp
        self.inflation = 0.05 if name == 'Egypt' else 0.02 # Egypt starts with higher base inflation
        self.monthly_growth = 0.03 / 12

        # Specific metrics
        self.suez_revenue = 800 if name == 'Egypt' else 0 # monthly approx in USD millions
        self.fdi_index = 100

    def step(self, oil_price, hormuz_closed, supply_chain_disruption):
        price_shock = (oil_price - 80) / 80

        if self.type_economy == 'Egypt':
            # Suez Canal revenues drop if Hormuz is closed (less tankers)
            # Also if global trade slows down
            if hormuz_closed:
                self.suez_revenue = 800 * 0.4 # 60% drop in energy/goods transit
            else:
                self.suez_revenue = 800 * max(0.8, 1 - (supply_chain_disruption / 200)) # trade slowdown

            if price_shock > 0:
                self.inflation += price_shock * 0.1 # Very sensitive to imported inflation
                monthly_gdp_growth = self.monthly_growth - min(0.01, price_shock * 0.003) - (0.005 if hormuz_closed else 0)
            else:
                self.inflation = max(0.05, self.inflation * 0.95)
                monthly_gdp_growth = self.monthly_growth

        elif self.type_economy == 'Gulf_Exporter':
            if hormuz_closed:
                # Can sell less volume but at astronomical prices? Only if they have alternative routes.
                # But regional war destroys FDI and causes capital flight.
                self.fdi_index *= 0.8
                self.inflation += price_shock * 0.02
                monthly_gdp_growth = -0.02 # Heavy contraction due to war and blocked exports
            else:
                if price_shock > 0:
                    monthly_gdp_growth = self.monthly_growth + price_shock * 0.005 # Oil boom
                else:
                    monthly_gdp_growth = self.monthly_growth
        else:
            # Global Importer
            if price_shock > 0:
                self.inflation = 0.02 + min(0.15, price_shock * 0.05)
                monthly_gdp_growth = self.monthly_growth - min(0.005, price_shock * 0.001)
            else:
                self.inflation = 0.02
                monthly_gdp_growth = self.monthly_growth

        self.current_gdp *= (1 + monthly_gdp_growth)

class GlobalEconomyModel:
    def __init__(self, hormuz_closure_start=None, closure_duration=10):
        self.steps = 0
        self.hormuz_closure_start = hormuz_closure_start
        self.closure_duration = closure_duration
        self.hormuz_closed = False
        self.oil_price = 80
        self.supply_chain_index = 100 # 100 is normal, higher is worse (delays, costs)

        self.producers = [
            ProducerAgent("MiddleEast_Hormuz", 20, True, alternative_capacity=6.5), # UAE, Saudi pipelines
            ProducerAgent("RestOfWorld", 80, False)
        ]

        self.economies = {
            "Global": RegionalEconomyAgent("Global", "Global_Importer", 100_000_000),
            "Egypt": RegionalEconomyAgent("Egypt", "Egypt", 400_000),
            "Gulf": RegionalEconomyAgent("Gulf", "Gulf_Exporter", 2_000_000)
        }

        self.history = []

    def step(self):
        self.steps += 1

        if self.hormuz_closure_start is not None:
            if self.steps == self.hormuz_closure_start:
                self.hormuz_closed = True
            elif self.steps == self.hormuz_closure_start + self.closure_duration:
                self.hormuz_closed = False

        for p in self.producers:
            p.step(self.hormuz_closed)

        supply = sum([p.production for p in self.producers])
        demand = 100 # Assume flat underlying demand for simplicity of shock math

        if supply < demand:
            shortfall = (demand - supply) / demand
            increase_factor = min(0.20, shortfall * 3)
            self.oil_price *= (1 + increase_factor)
            self.supply_chain_index += min(20, shortfall * 100) # Supply chains jam up
        else:
            self.oil_price = max(80, self.oil_price * 0.95)
            self.supply_chain_index = max(100, self.supply_chain_index * 0.95)

        for eco in self.economies.values():
            eco.step(self.oil_price, self.hormuz_closed, self.supply_chain_index)

        self.history.append({
            "Month": self.steps,
            "Supply": supply,
            "Oil_Price": self.oil_price,
            "Supply_Chain_Index": self.supply_chain_index,
            "Global_GDP": self.economies["Global"].current_gdp,
            "Global_Inflation": self.economies["Global"].inflation,
            "Egypt_GDP": self.economies["Egypt"].current_gdp,
            "Egypt_Inflation": self.economies["Egypt"].inflation,
            "Egypt_Suez_Revenue": self.economies["Egypt"].suez_revenue,
            "Gulf_GDP": self.economies["Gulf"].current_gdp,
            "Hormuz_Closed": self.hormuz_closed
        })

if __name__ == "__main__":
    def run_sim(name, closure_start, duration):
        model = GlobalEconomyModel(hormuz_closure_start=closure_start, closure_duration=duration)
        for _ in range(24): model.step()
        df = pd.DataFrame(model.history)
        df.to_csv(f"strategic_scenario_{name}.csv", index=False)
        return df

    df_base = run_sim("baseline", None, 0)
    df_short = run_sim("short", 3, 3)
    df_med = run_sim("medium", 3, 6)
    df_long = run_sim("long", 3, 12)

    print("Strategic Simulations complete.")
