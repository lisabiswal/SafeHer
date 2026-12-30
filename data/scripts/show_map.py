"""Show the risk map in the browser. Save as data/scripts/show_map.py"""
import webbrowser
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

import geopandas as gpd

g = gpd.read_file("data/processed/risk.geojson")

# Colours are relative: lowest, middle and highest third
low, high = g.risk.quantile([0.33, 0.66])
colors = g.risk.apply(
    lambda r: "#2a9d3f" if r < low else "#f4a300" if r < high else "#d62828"
).tolist()
g.explore(color=colors, tooltip=["risk"]).save("data/processed/risk_map.html")

handler = partial(SimpleHTTPRequestHandler, directory="data/processed")
server = ThreadingHTTPServer(("127.0.0.1", 8000), handler)
webbrowser.open("http://localhost:8000/risk_map.html")
print("Map is open. Press Ctrl+C to stop.")
server.serve_forever()