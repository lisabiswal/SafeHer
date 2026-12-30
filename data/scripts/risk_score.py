"""Preliminary risk score for each road segment. Save as data/scripts/risk_score.py"""
from pathlib import Path

import numpy as np
import osmnx as ox
import pandas as pd

PLACE = "MVP Colony, Visakhapatnam, India"  # change to your area

# Road segments
G = ox.project_graph(ox.graph_from_address(PLACE, dist=1500, network_type="walk"))
edges = ox.graph_to_gdfs(G, nodes=False)

# 1. Lighting: unknown = 0.5
if "lit" in edges:
    edges["light_risk"] = edges["lit"].astype(str).map({"yes": 0, "no": 1}).fillna(0.5)
else:
    edges["light_risk"] = 0.5

# 2. Estimated activity: 5 or more places within 100 m = busy
places = ox.features_from_address(
    PLACE, {"shop": True, "amenity": True, "highway": "bus_stop"}, dist=1600
).to_crs(edges.crs)
points = places.geometry.representative_point()
pairs = points.sindex.query(edges.geometry, predicate="dwithin", distance=100)
counts = np.bincount(pairs[0], minlength=len(edges))
edges["empty_risk"] = 1 - np.clip(counts / 5, 0, 1)

# 3. Distance to police or hospital: 1 km or more = 1
help_pts = ox.features_from_address(
    PLACE, {"amenity": ["police", "hospital"]}, dist=3000
).to_crs(edges.crs)
edges["help_risk"] = (edges.distance(help_pts.geometry.union_all()) / 1000).clip(upper=1)

# 4. Isolation: fewer road connections = higher risk
degree = dict(G.to_undirected().degree())
u = pd.Series(edges.index.get_level_values("u"), index=edges.index)
v = pd.Series(edges.index.get_level_values("v"), index=edges.index)
avg_degree = (u.map(degree) + v.map(degree)) / 2
edges["isolation_risk"] = 1 - ((avg_degree - 1) / 3).clip(0, 1)

# 5. Distance to bus stops
try:
    stops = ox.features_from_address(PLACE, {"highway": "bus_stop"}, dist=3000).to_crs(edges.crs)
    edges["transport_risk"] = (edges.distance(stops.geometry.union_all()) / 1000).clip(upper=1)
except ox._errors.InsufficientResponseError:
    edges["transport_risk"] = 0.5

# Weights are starting assumptions
edges["risk"] = (
    0.30 * edges["light_risk"]
    + 0.25 * edges["empty_risk"]
    + 0.25 * edges["help_risk"]
    + 0.15 * edges["isolation_risk"]
    + 0.05 * edges["transport_risk"]
)

Path("data/processed").mkdir(parents=True, exist_ok=True)
edges[["risk", "geometry"]].to_file("data/processed/risk.geojson", driver="GeoJSON")
print(edges["risk"].describe())