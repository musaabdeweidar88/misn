import networkx as nx

# Create a directed graph to represent capital flows and technological support
G = nx.DiGraph()

# Nodes: Countries, Corporations, Proxies, Assets
nodes = [
    # Primary Nodes
    "US_Defense", "Palantir", "Israel_Defense (Elbit/IAI)", "UAE_Tech (G42)",
    "Trump_Orgs", "Witkoff_Group", "World_Liberty_Financial (Crypto)",
    # Regional Hubs
    "ADGM_Crypto_Hub (Abu Dhabi)", "Dubai_Crypto_VCFunds", "TelAviv_Web3_Devs",
    # Assets
    "Bitcoin", "Tokenized_Gold", "Petrodollars",
    # The Crisis
    "Hormuz_Crisis", "Oil_Price_Spike",
]
G.add_nodes_from(nodes)

# Edges (Source, Target, Weight)
# Weight represents strength/volume of interaction
edges = [
    ("Hormuz_Crisis", "Oil_Price_Spike", 10),
    ("Oil_Price_Spike", "Petrodollars", 9),

    # UAE - Israel Tech & Capital Nexus (Abraham Accords driven)
    ("UAE_Tech (G42)", "Israel_Defense (Elbit/IAI)", 8),
    ("Israel_Defense (Elbit/IAI)", "Palantir", 9),
    ("Palantir", "UAE_Tech (G42)", 7),

    # Flow of Petrodollars & Capital flight
    ("Petrodollars", "Dubai_Crypto_VCFunds", 8),
    ("Petrodollars", "ADGM_Crypto_Hub (Abu Dhabi)", 7),

    # Crypto Development & Front Companies
    ("TelAviv_Web3_Devs", "World_Liberty_Financial (Crypto)", 6),
    ("Dubai_Crypto_VCFunds", "World_Liberty_Financial (Crypto)", 8),
    ("ADGM_Crypto_Hub (Abu Dhabi)", "Bitcoin", 9),
    ("Dubai_Crypto_VCFunds", "Bitcoin", 9),
    ("Dubai_Crypto_VCFunds", "Tokenized_Gold", 8),

    # Trump/Witkoff nexus connecting US capital to UAE Crypto
    ("Trump_Orgs", "Witkoff_Group", 10),
    ("Witkoff_Group", "World_Liberty_Financial (Crypto)", 10),
    ("World_Liberty_Financial (Crypto)", "Dubai_Crypto_VCFunds", 7), # Moving funds offshore
    ("World_Liberty_Financial (Crypto)", "Bitcoin", 9),

    # The ultimate "Safe Haven" routing
    ("Hormuz_Crisis", "Bitcoin", 8),
    ("Hormuz_Crisis", "Tokenized_Gold", 9),
    ("Oil_Price_Spike", "Bitcoin", 7)
]
G.add_weighted_edges_from(edges)

# Calculate centrality (Who are the real "Proxies" or "Middlemen"?)
betweenness = nx.betweenness_centrality(G, weight='weight')
degree = nx.degree_centrality(G)

print("--- Network Analysis: Central Proxy Nodes ---")
sorted_nodes = sorted(betweenness.items(), key=lambda item: item[1], reverse=True)
for node, score in sorted_nodes[:5]:
    print(f"Node: {node}, Betweenness Score (Proxy Value): {score:.4f}")

print("\n--- Network Analysis: Highest Degree Nodes (Centers of Gravity) ---")
sorted_degree = sorted(degree.items(), key=lambda item: item[1], reverse=True)
for node, score in sorted_degree[:5]:
    print(f"Node: {node}, Connectivity Score: {score:.4f}")
