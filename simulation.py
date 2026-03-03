import random
import pandas as pd

class ProducerAgent:
    def __init__(self, region, capacity, is_hormuz_dependent):
        self.region = region
        self.capacity = capacity
        self.production = capacity
        self.is_hormuz_dependent = is_hormuz_dependent

    def step(self, hormuz_closed):
        if hormuz_closed and self.is_hormuz_dependent:
            self.production = self.capacity * 0.1
        else:
            self.production = self.capacity

class ConsumerAgent:
    def __init__(self, demand, base_gdp):
        self.demand = demand
        self.current_gdp = base_gdp
        self.inflation = 0.02

    def step(self, oil_price):
        price_shock = (oil_price - 80) / 80
        if price_shock > 0:
            self.inflation = 0.02 + price_shock * 0.05
            gdp_growth = 0.02 - price_shock * 0.03
        else:
            self.inflation = 0.02
            gdp_growth = 0.02
        self.current_gdp *= (1 + gdp_growth)

class MarketAgent:
    def __init__(self):
        self.gold_price = 2000
        self.usd_index = 100

    def step(self, oil_price):
        price_shock = (oil_price - 80) / 80
        if price_shock > 0:
            self.gold_price += self.gold_price * price_shock * 0.02
            self.usd_index += self.usd_index * price_shock * 0.01

class GlobalEconomyModel:
    def __init__(self, hormuz_closure_start=None, closure_duration=10):
        self.steps = 0
        self.hormuz_closure_start = hormuz_closure_start
        self.closure_duration = closure_duration
        self.hormuz_closed = False
        self.oil_price = 80

        # 100M barrels/day global demand roughly
        # Hormuz accounts for ~20-25M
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
            self.oil_price *= (1 + shortfall * 1.5) # Oil prices are highly inelastic
        else:
            self.oil_price = max(80, self.oil_price * 0.90) # Corrects if supply meets demand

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
    model_base = GlobalEconomyModel()
    for _ in range(24): model_base.step()
    df_base = pd.DataFrame(model_base.history)

    model_short = GlobalEconomyModel(hormuz_closure_start=3, closure_duration=3)
    for _ in range(24): model_short.step()
    df_short = pd.DataFrame(model_short.history)

    model_long = GlobalEconomyModel(hormuz_closure_start=3, closure_duration=12)
    for _ in range(24): model_long.step()
    df_long = pd.DataFrame(model_long.history)

    print("Base Max Oil Price:", df_base['Oil_Price'].max())
    print("Short Closure Max Oil Price:", df_short['Oil_Price'].max())
    print("Long Closure Max Oil Price:", df_long['Oil_Price'].max())

    df_long.to_csv("scenario_long.csv", index=False)
    df_short.to_csv("scenario_short.csv", index=False)
    print("Simulation complete.")
