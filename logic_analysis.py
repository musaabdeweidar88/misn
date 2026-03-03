import numpy as np
import skfuzzy as fuzz

print("--- Fuzzy Logic Analysis: Mapping the Gray Zone of 'Proxy' Funding ---")
# Let's say we have an index (0 to 100) of how "gray" or "unregulated" a transaction is.
# Factors: Sanction evasion need (x), Offshore availability (y)
x = np.arange(0, 101, 1)

# Fuzzy memberships for Sanction Evasion Need (War Economy)
evasion_low = fuzz.trimf(x, [0, 0, 50])
evasion_high = fuzz.trimf(x, [50, 100, 100])

# In a full war (Hormuz closed), evasion need is 90%
degree_low = fuzz.interp_membership(x, evasion_low, 90)
degree_high = fuzz.interp_membership(x, evasion_high, 90)

print(f"Fuzzy Truth: Degree of 'High Sanction Evasion Need': {degree_high:.2f}")
print("Conclusion: The system mathematically shifts towards unregulated networks (DeFi/Crypto Proxies).\n")


print("--- Neutrosophic Logic Analysis: Stability of the UAE-Israel-US Tech Nexus ---")
# Neutrosophic logic handles T (Truth), I (Indeterminacy), F (Falsity)
# Scenario: "The UAE-Israel tech and crypto alliance remains stable during an Iran War"

# Truth (T): Economic alignment, Abraham Accords, shared defense tech (Palantir/G42)
T = 0.85

# Falsity (F): Geopolitical risk, domestic Arab public pressure, direct Iranian missile threats to Dubai/Abu Dhabi
F = 0.60

# Indeterminacy (I): The unknown factor (Will Trump/US actually protect the infrastructure? Will crypto regulations change mid-war?)
I = 0.40

print(f"Truth (Shared Interests): {T}")
print(f"Falsity (Geopolitical Rupture Risks): {F}")
print(f"Indeterminacy (The Fog of War): {I}")

# Neutrosophic evaluation: if T > F, the alliance holds, but high I and F mean it operates in the shadows.
if T > F and I > 0.3:
    print("Neutrosophic Conclusion: The alliance SURVIVES but goes 'UNDERGROUND'.")
    print("Public diplomacy may freeze, but hidden financial/tech channels (Crypto, Palantir intelligence sharing) will intensify exponentially in the gray zone.")
else:
    print("Neutrosophic Conclusion: The alliance collapses under pressure.")
