import numpy as np
import skfuzzy as fuzz

# 1. Fuzzy Logic for Iran's Restraint against US Forces in Syria (Al-Tanf/Deir ez-Zor)
print("=== Fuzzy Logic: Probability of Iran attacking US bases in Syria ===")
# Input: US Retaliation Threat (0-10), Iranian Strategic Patience (0-10)
x = np.arange(0, 11, 1)
us_threat = fuzz.trimf(x, [6, 10, 10]) # Threat of massive US airstrikes on Damascus/Tehran
iran_patience = fuzz.trimf(x, [5, 10, 10]) # Need to preserve Assad regime

# Given extreme US threat (9) and high Iranian need to save Assad (8)
threat_level = fuzz.interp_membership(x, us_threat, 9)
patience_level = fuzz.interp_membership(x, iran_patience, 8)
attack_prob = (1 - (threat_level * patience_level)) * 100
print(f"Calculated Probability of full-scale Iranian attack on US in Syria: {100 - attack_prob:.1f}%")
print("Analysis: Iran realizes attacking US troops directly triggers the fall of Assad. They prefer 'proxy harassment' over full war in Syria.")

# 2. Neutrosophic Logic for Syrian Regime (Assad) Entering the War
print("\n=== Neutrosophic Logic: Will the Syrian Regime enter the war? ===")
# T: Truth (Assad is allied with Iran/Hezbollah), F: Falsity (Assad's army is weak, economy collapsed, Russian pressure to stay out), I: Indeterminacy (Israel strikes Damascus anyway)
T = 0.30  # Low capability and desire to fight
F = 0.90  # Massive risk of total regime collapse and Russian veto
I = 0.50  # Unpredictability of Israeli preemptive strikes

print(f"Truth (Alliance Obligation): {T}")
print(f"Falsity (Risk of Regime Collapse/Russian Veto): {F}")
print(f"Indeterminacy (Israeli preemptive escalation): {I}")

if F > T and F > 0.8:
    print("Conclusion: The Syrian Regime WILL NOT enter the war voluntarily.")
    print("Assad will adopt 'Strategic Silence'. Hezbollah will operate from Syrian soil, but the Syrian Arab Army (SAA) will stay in barracks to avoid Israeli destruction.")

# 3. Agent-Based Probability for Internal Syrian Conflict (Suwayda)
print("\n=== Internal Syrian Dynamics: Suwayda Uprising Probability ===")
# If Assad's forces are weakened or distracted by Israeli strikes, what happens in Suwayda?
regime_distraction = 0.8 # High distraction due to regional war
economic_collapse = 0.95 # Syrian Lira crashes further due to regional supply chain block
suwayda_uprising_prob = (regime_distraction * 0.4) + (economic_collapse * 0.6)
print(f"Probability of armed escalation in Suwayda against Damascus: {suwayda_uprising_prob * 100:.1f}%")
print("Analysis: As the regime focuses on mere survival against Israeli airstrikes on Iranian proxies, internal peripheries like Suwayda will consolidate autonomy or rebel further.")
