import pandas as pd

class ProducerAgent:
    def __init__(self, region, capacity, is_hormuz_dependent):
        self.region = region
        self.capacity = capacity
        self.production = capacity
        self.is_hormuz_dependent = is_hormuz_dependent

    def step(self, hormuz_closed):
        if hormuz_closed and self.is_hormuz_dependent:
            # 13.5M barrels lost. Out of 20M. So ~6.5M continues via pipeline.
            # Total world production ~100M. Loss is ~13.5%.
            self.production = self.capacity * (1 - 0.675)
        else:
            self.production = self.capacity

class ConsumerAgent:
    def __init__(self, demand, base_gdp):
        self.demand = demand
        self.current_gdp = base_gdp
        self.inflation = 0.02
        self.monthly_growth = 0.02 / 12

    def step(self, oil_price):
        price_shock = (oil_price - 80) / 80
        if price_shock > 0:
            # Inflation rises realistically (maxes out around 15-20% for 4x oil price)
            self.inflation = 0.02 + min(0.15, price_shock * 0.05)
            # GDP drops by up to 0.5% per month for extreme shocks
            monthly_gdp_growth = self.monthly_growth - min(0.005, price_shock * 0.001)
        else:
            self.inflation = 0.02
            monthly_gdp_growth = self.monthly_growth
        self.current_gdp *= (1 + monthly_gdp_growth)

class MarketAgent:
    def __init__(self):
        self.gold_price = 2000
        self.usd_index = 100

    def step(self, oil_price):
        price_shock = (oil_price - 80) / 80
        if price_shock > 0:
            # Gold rises up to 2% per month
            self.gold_price += self.gold_price * min(0.02, price_shock * 0.005)
            # USD Index rises slightly
            self.usd_index += self.usd_index * min(0.01, price_shock * 0.002)
        else:
            self.gold_price = max(2000, self.gold_price * 0.99)
            self.usd_index = max(100, self.usd_index * 0.99)

class GlobalEconomyModel:
    def __init__(self, hormuz_closure_start=None, closure_duration=10):
        self.steps = 0
        self.hormuz_closure_start = hormuz_closure_start
        self.closure_duration = closure_duration
        self.hormuz_closed = False
        self.oil_price = 80

        self.producers = [
            ProducerAgent("MiddleEast_Hormuz", 20, True),
            ProducerAgent("RestOfWorld", 80, False)
        ]
        self.consumer = ConsumerAgent(100, 100_000_000)
        self.market = MarketAgent()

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
        demand = self.consumer.demand

        if supply < demand:
            shortfall = (demand - supply) / demand
            # Cap price increase at 20% per month to be highly realistic
            increase_factor = min(0.20, shortfall * 3)
            self.oil_price *= (1 + increase_factor)
        else:
            self.oil_price = max(80, self.oil_price * 0.95)

        self.consumer.step(self.oil_price)
        self.market.step(self.oil_price)

        self.history.append({
            "Month": self.steps,
            "Supply": supply,
            "Demand": demand,
            "Oil_Price": self.oil_price,
            "Gold_Price": self.market.gold_price,
            "USD_Index": self.market.usd_index,
            "Global_GDP": self.consumer.current_gdp,
            "Inflation": self.consumer.inflation,
            "Hormuz_Closed": self.hormuz_closed
        })

if __name__ == "__main__":
    def run_sim(name, closure_start, duration):
        model = GlobalEconomyModel(hormuz_closure_start=closure_start, closure_duration=duration)
        for _ in range(24): model.step()
        df = pd.DataFrame(model.history)
        df.to_csv(f"scenario_{name}.csv", index=False)
        return df

    df_base = run_sim("baseline", None, 0)
    df_short = run_sim("short", 3, 3)
    df_med = run_sim("medium", 3, 6)
    df_long = run_sim("long", 3, 12)

    print("Final Simulations complete. Key metrics:\n")

    for name, df in [("Baseline", df_base), ("Short (3M)", df_short), ("Medium (6M)", df_med), ("Long (12M)", df_long)]:
        max_oil = df['Oil_Price'].max()
        max_gold = df['Gold_Price'].max()
        peak_inf = df['Inflation'].max() * 100
        gdp_change = ((df['Global_GDP'].iloc[-1] - df['Global_GDP'].iloc[0]) / df['Global_GDP'].iloc[0]) * 100
        print(f"--- {name} ---")
        print(f"Max Oil Price: ${max_oil:.2f}")
        print(f"Max Gold Price: ${max_gold:.2f}")
        print(f"Peak Inflation: {peak_inf:.2f}%")
        print(f"24-Month GDP Growth: {gdp_change:.2f}%")
        print()
