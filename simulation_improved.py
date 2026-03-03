import pandas as pd

class ProducerAgent:
    def __init__(self, region, capacity, is_hormuz_dependent):
        self.region = region
        self.capacity = capacity
        self.production = capacity
        self.is_hormuz_dependent = is_hormuz_dependent

    def step(self, hormuz_closed):
        if hormuz_closed and self.is_hormuz_dependent:
            self.production = self.capacity * 0.1 # 90% drop
        else:
            self.production = self.capacity

class ConsumerAgent:
    def __init__(self, demand, base_gdp):
        self.demand = demand
        self.current_gdp = base_gdp
        self.inflation = 0.02
        self.base_growth = 0.02

    def step(self, oil_price):
        price_shock = (oil_price - 80) / 80
        if price_shock > 0:
            self.inflation = 0.02 + price_shock * 0.04
            gdp_growth = self.base_growth - price_shock * 0.015 # Milder realistic shock
        else:
            self.inflation = 0.02
            gdp_growth = self.base_growth
        self.current_gdp *= (1 + gdp_growth)

class MarketAgent:
    def __init__(self):
        self.gold_price = 2000
        self.usd_index = 100

    def step(self, oil_price):
        price_shock = (oil_price - 80) / 80
        if price_shock > 0:
            self.gold_price += self.gold_price * price_shock * 0.01 # Modest monthly growth
            self.usd_index += self.usd_index * price_shock * 0.005 # Dollar index rise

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

        # Calculate oil price dynamically
        if supply < demand:
            shortfall = (demand - supply) / demand
            # Supply elasticity is low in short term, price spikes heavily. Let's cap max monthly rise at 50%
            increase = min(0.5, shortfall * 1.5)
            self.oil_price *= (1 + increase)
        else:
            # Revert slowly to mean
            self.oil_price = max(80, self.oil_price * 0.90)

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
    df_short = run_sim("short", 3, 3) # Months 3-5 closed
    df_med = run_sim("medium", 3, 6) # Months 3-8 closed
    df_long = run_sim("long", 3, 12) # Months 3-14 closed

    print("Simulations complete. Outputting key metrics:\n")

    for name, df in [("Baseline", df_base), ("Short (3M)", df_short), ("Medium (6M)", df_med), ("Long (12M)", df_long)]:
        max_oil = df['Oil_Price'].max()
        max_gold = df['Gold_Price'].max()
        peak_inf = df['Inflation'].max() * 100
        gdp_change = ((df['Global_GDP'].iloc[-1] - df['Global_GDP'].iloc[0]) / df['Global_GDP'].iloc[0]) * 100
        print(f"--- {name} ---")
        print(f"Max Oil Price: ${max_oil:.2f}")
        print(f"Max Gold Price: ${max_gold:.2f}")
        print(f"Peak Inflation: {peak_inf:.2f}%")
        print(f"24-Month GDP Growth/Contraction: {gdp_change:.2f}%")
        print()
