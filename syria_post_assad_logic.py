import numpy as np
import skfuzzy as fuzz

print("=== Fuzzy Logic: Hezbollah's Supply Line Viability in Post-Assad Syria (March 2026) ===")
# Input: Hostile territory in Syria (0-10), Israeli Air Superiority (0-10)
x = np.arange(0, 11, 1)

# Since Assad fell ~late 2024 / early 2025, Syria is controlled by hostile factions to Iran (HTS, SNA, SDF, local Sunni tribes)
hostility_level = fuzz.trimf(x, [7, 10, 10]) # High hostility to Iranian convoys
israeli_air_cover = fuzz.trimf(x, [8, 10, 10]) # Total dominance over Syrian airspace

# Given the reality of March 2026
hostility = fuzz.interp_membership(x, hostility_level, 9)
air_cover = fuzz.interp_membership(x, israeli_air_cover, 10)
supply_line_viability = (1 - (hostility * air_cover)) * 100

print(f"Calculated Viability of Iranian ground supply to Hezbollah via Syria: {supply_line_viability:.1f}%")
print("Analysis: The 'Shia Crescent' land bridge is functionally severed. Hezbollah is fighting from a finite, besieged stockpile in Lebanon.")

print("\n=== Neutrosophic Logic: Will the new Syrian factions attack remaining Iranian/Hezbollah pockets? ===")
# T: Truth (Factions hate Iran/Hezbollah and want revenge for the past decade)
T = 0.95
# F: Falsity (Factions are too busy fighting each other or rebuilding to attack)
F = 0.40
# I: Indeterminacy (Turkish/US restraint orders to factions)
I = 0.30

if T > F and T > 0.8:
    print("Neutrosophic Conclusion: HIGH PROBABILITY of full-scale internal cleansing.")
    print("The post-Assad Syrian factions (HTS, SNA, local militias) are actively hunting down remaining IRGC cells and Hezbollah stragglers.")
    print("This explains why Iran has not launched major attacks against US bases in Syria: Iran has lost its strategic depth there and is fighting for mere survival on Syrian soil against local uprisings.")
