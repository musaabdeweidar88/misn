# GCC Timeline Impact Analysis
print("=== GCC Timeline Analysis: Short-term vs Long-term War ===")
# Short War (1-3 Months)
oil_revenue_short = 130 # price per barrel
fdi_drop_short = 0.15 # 15% drop in Foreign Direct Investment
security_spend_short = 0.05 # 5% increase in defense spending (Iron Dome/Patriot reloads)
gcc_gdp_short = (oil_revenue_short * 0.4) - (fdi_drop_short * 100) - (security_spend_short * 100)

print(f"--- Short War (1-3 Months) ---")
print("Economic Status: Highly profitable due to oil spike ($130+). FDI drops temporarily, but manageable.")
print("Security Strategy: Rely on US umbrella. Wait for swift decapitation of Iranian proxies.")

# Long War (6-12+ Months)
oil_revenue_long = 200 # price per barrel (Hyper-inflationary)
fdi_drop_long = 0.60 # 60% drop in FDI as Gulf becomes an active warzone
security_spend_long = 0.30 # 30% increase in defense spending
# Supply chain collapse means food/import inflation destroys the oil profits
inflation_penalty = 50
gcc_gdp_long = (oil_revenue_long * 0.4) - (fdi_drop_long * 100) - (security_spend_long * 100) - inflation_penalty

print(f"\n--- Long War (6-12+ Months) ---")
print("Economic Status: Disaster. Oil profits are erased by 60% FDI collapse, massive defense spending, and severe food/import inflation.")
print("Security Strategy: If Hormuz remains closed and Iranian missiles target Gulf desalination plants or Aramco, the GCC enters an existential crisis.")
print("Mega-Projects (e.g., NEOM, Dubai Real Estate): Will freeze entirely as foreign capital flees the region for safe havens (US Treasury / Gold).")
