import numpy as np
import pandas as pd
from sklearn.neural_network import MLPRegressor
from sklearn.model_selection import train_test_split

# Synthesizing 1000 days of hypothetical war-time capital flow data
np.random.seed(42)
days = 1000

# Input features (The Crisis Triggers)
oil_price = np.random.normal(150, 40, days)  # Spike from 80 up to 200+
fear_index = np.random.normal(80, 10, days)  # VIX-like index, extremely high (war)
supply_chain_disruption = np.random.normal(150, 30, days) # Index base 100
sanctions_intensity = np.random.uniform(50, 100, days) # Higher means more restricted traditional finance

# The hidden relationships (The "Proxy" logic)
# As sanctions and oil rise, capital moves aggressively to Crypto/Gold via Dubai/Tel Aviv
bitcoin_inflow_proxy = (oil_price * 0.4) + (fear_index * 1.5) + (sanctions_intensity * 2) + np.random.normal(0, 20, days)
tokenized_gold_inflow = (oil_price * 0.3) + (fear_index * 2) + np.random.normal(0, 15, days)
palantir_stock_growth = (supply_chain_disruption * 0.5) + (fear_index * 1.2) + np.random.normal(0, 10, days)

# Dataframe
X = pd.DataFrame({
    'Oil_Price': oil_price,
    'Fear_Index': fear_index,
    'Supply_Chain_Disruption': supply_chain_disruption,
    'Sanctions_Intensity': sanctions_intensity
})
y = pd.DataFrame({
    'Bitcoin_Inflow_Millions': bitcoin_inflow_proxy,
    'Token_Gold_Inflow_Millions': tokenized_gold_inflow,
    'Defense_Tech_Growth_Percent': palantir_stock_growth / 10 # Scaled
})

# Train Neural Network to learn these hidden relationships
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Multi-layer Perceptron (Neural Network)
nn = MLPRegressor(hidden_layer_sizes=(64, 32), max_iter=2000, random_state=42)
nn.fit(X_train, y_train)

# Evaluate
score = nn.score(X_test, y_test)
print(f"Neural Network Accuracy (R2 Score): {score:.4f}")

# Simulating the ultimate "Active Crisis" Day (Supreme Leader Dead, Hormuz Closed)
# Oil hits $200, Fear is at max (100), Supply Chain is blocked (200), Sanctions are max (100)
crisis_day = pd.DataFrame({
    'Oil_Price': [200],
    'Fear_Index': [100],
    'Supply_Chain_Disruption': [200],
    'Sanctions_Intensity': [100]
})
predictions = nn.predict(crisis_day)

print("\n--- Neural Network Prediction for 'Active Crisis' Scenario ---")
print(f"Predicted Daily Capital Inflow to Crypto Proxies (Dubai/Web3 hubs): ${predictions[0][0]:.2f} Million")
print(f"Predicted Daily Inflow to Tokenized Gold: ${predictions[0][1]:.2f} Million")
print(f"Predicted Defense Tech (e.g. Palantir) Stock Surge: {predictions[0][2]:.2f}%")
