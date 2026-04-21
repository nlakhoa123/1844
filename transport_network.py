# ============================================================
# Singapore MRT Network Visualizer
# This program builds a graph of MRT stations and connections,
# then draws the network map with distances between stations.
# ============================================================

import numpy as np
import pandas as pd
import networkx as nx           # Library for building and drawing graphs (nodes + edges)
import matplotlib.pyplot as plt  # Library for plotting and visualization

# --- Step 1: Ask the user which distance unit they prefer ---
unit = input("Choose unit (km/miles): ").strip().lower()
km_to_miles = 0.621371  # Conversion factor: 1 km = 0.621371 miles

# --- Step 2: Create an empty undirected graph ---
# Each station will be a node; each track segment will be an edge with a distance weight.
G = nx.Graph()

# --- Step 3: Define the edges (connections) for each MRT line ---
# Each entry is a tuple: (Station A, Station B, distance in km)

# Downtown Line (DTL) — runs through the eastern part of Singapore
dtl_edges = [
    ("Mattar",      "MacPherson",  1.20),
    ("MacPherson",  "Ubi",         1.30),
    ("Ubi",         "Kaki Bukit",  1.22),
    ("Kaki Bukit",  "Bedok North", 1.30),
    ("Bedok North", "Bedok Res",   1.10),
]

# East West Line (EWL) — runs horizontally across Singapore
ewl_edges = [
    ("Aljunied",   "Paya Lebar",  1.16),
    ("Paya Lebar", "Eunos",       1.10),
    ("Eunos",      "Kembangan",   1.11),
    ("Kembangan",  "Bedok",       1.40),
    ("Bedok",      "Tanah Merah", 1.50),
]

# Circle Line (CCL) — forms a loop around the city centre
ccl_edges = [
    ("Tai Seng",    "MacPherson",  1.10),
    ("MacPherson",  "Paya Lebar",  1.05),
    ("Paya Lebar",  "Dakota",      1.32),
    ("Dakota",      "Mountbatten", 1.10),
    ("Mountbatten", "Stadium",     0.90),
    ("Bishan",      "Tai Seng",    3.20),
]

# North South Line (NSL) — runs vertically along the west side
nsl_edges = [
    ("Bishan",    "Braddell",  1.50),
    ("Braddell",  "Toa Payoh", 1.20),
    ("Toa Payoh", "Novena",    1.80),
    ("Novena",    "Newton",    1.00),
    ("Newton",    "Orchard",   1.10),
]

# North East Line (NEL) — runs diagonally from south to north-east
nel_edges = [
    ("HarbourFront", "Outram Park",  2.10),
    ("Outram Park",  "Chinatown",    0.80),
    ("Chinatown",    "Clarke Quay",  0.90),
    ("Clarke Quay",  "Dhoby Ghaut",  1.00),
    ("Dhoby Ghaut",  "Newton",       1.30),
]

# --- Step 4: Define colors and full names for each line ---
# Colors match the official Singapore MRT line colors.
line_colors = {
    "DTL": "#0072CE",   # Blue
    "EWL": "#009645",   # Green
    "CCL": "#FA9E0D",   # Orange
    "NSL": "#D42E12",   # Red
    "NEL": "#9B26AF",   # Purple
}
line_labels = {
    "DTL": "Downtown Line",
    "EWL": "East West Line",
    "CCL": "Circle Line",
    "NSL": "North South Line",
    "NEL": "North East Line",
}

# Group all lines together for easy iteration
all_edges = {
    "DTL": dtl_edges, "EWL": ewl_edges, "CCL": ccl_edges,
    "NSL": nsl_edges, "NEL": nel_edges,
}

# --- Step 5: Add all edges (track segments) into the graph ---
# We store both km and miles as edge attributes so we can display either unit.
# We also skip duplicates — interchange stations are shared by multiple lines.
for line, edges in all_edges.items():
    for a, b, km in edges:
        if not G.has_edge(a, b):
            G.add_edge(a, b, km=round(km, 2),
                       miles=round(km * km_to_miles, 2), line=line)

# --- Step 6: Record which line each station belongs to ---
# This is used later to colour each station dot correctly.
# If a station appears on multiple lines (interchange), it keeps the first line's colour,
# but will be drawn differently as an interchange node anyway.
node_line = {}
for line, edges in all_edges.items():
    for a, b, km in edges:
        if a not in node_line:
            node_line[a] = line
        if b not in node_line:
            node_line[b] = line

# --- Step 7: Set the (x, y) position of every station on the map ---
# These coordinates are manually chosen to roughly reflect real geography.
# x increases going right (east), y increases going up (north).
pos = {
    # NSL stations — spaced further apart vertically so distance labels don't overlap
    "Bishan":        (-3.0,  6.5),
    "Braddell":      (-3.0,  4.8),
    "Toa Payoh":     (-3.0,  3.1),
    "Novena":        (-3.0,  1.4),
    "Newton":        (-3.0, -1.0),
    "Orchard":       (-3.0, -2.5),

    # NEL stations — diagonal path going south-west
    "Dhoby Ghaut":   (-1.8, -1.0),
    "Clarke Quay":   (-0.8, -2.0),
    "Chinatown":     ( 0.2, -3.0),
    "Outram Park":   ( 1.2, -4.0),
    "HarbourFront":  ( 2.2, -5.0),

    # EWL stations — horizontal row in the middle of the map
    "Aljunied":      (-2.0,  0.0),
    "Paya Lebar":    ( 0.0,  0.0),
    "Eunos":         ( 2.0,  0.0),
    "Kembangan":     ( 4.0,  0.0),
    "Bedok":         ( 6.0,  0.0),
    "Tanah Merah":   ( 8.0,  0.0),

    # CCL stations — arc curving through the centre
    "Tai Seng":      (-1.5,  3.0),
    "MacPherson":    (-0.5,  1.8),
    "Dakota":        ( 1.0, -1.5),
    "Mountbatten":   ( 2.0, -3.0),
    "Stadium":       ( 3.0, -4.5),

    # DTL stations — horizontal row above the EWL
    "Mattar":        (-2.0,  1.8),
    "Ubi":           ( 1.0,  1.8),
    "Kaki Bukit":    ( 2.5,  1.8),
    "Bedok North":   ( 4.0,  1.8),
    "Bedok Res":     ( 5.5,  1.8),
}

# --- Step 8: Fine-tune label positions so text doesn't overlap station dots ---
# Each value is an (x_offset, y_offset) relative to the station's position.
# Positive y_offset = label appears above the dot; negative = below; etc.
label_offset = {
    # NSL — labels go to the left of the dot
    "Bishan":        (-0.55,  0.0),
    "Braddell":      (-0.55,  0.0),
    "Toa Payoh":     (-0.55,  0.0),
    "Novena":        (-0.55,  0.0),
    "Newton":        (-0.55,  0.0),
    "Orchard":       (-0.55,  0.0),

    # NEL — labels go to the right or below
    "Dhoby Ghaut":   ( 0.05,  0.38),
    "Clarke Quay":   ( 0.55,  0.0),
    "Chinatown":     ( 0.55,  0.0),
    "Outram Park":   ( 0.60,  0.0),
    "HarbourFront":  ( 0.0,  -0.42),

    # EWL — labels go above the dot
    "Aljunied":      ( 0.0,   0.38),
    "Paya Lebar":    ( 0.25,  0.42),
    "Eunos":         ( 0.0,   0.38),
    "Kembangan":     ( 0.0,   0.38),
    "Bedok":         ( 0.0,   0.38),
    "Tanah Merah":   ( 0.0,   0.38),

    # CCL
    "Tai Seng":      (-0.50,  0.0),
    "MacPherson":    ( 0.50, -0.25),
    "Dakota":        ( 0.55,  0.0),
    "Mountbatten":   ( 0.60,  0.0),
    "Stadium":       ( 0.55,  0.0),

    # DTL — labels go above the dot
    "Mattar":        (-0.50,  0.0),
    "Ubi":           ( 0.0,   0.38),
    "Kaki Bukit":    ( 0.0,   0.38),
    "Bedok North":   ( 0.0,   0.45),
    "Bedok Res":     ( 0.0,   0.38),
}

# Compute final label coordinates by adding the offset to each station's position.
# Falls back to a small upward offset (0, 0.38) for any station not listed above.
label_pos = {
    n: (pos[n][0] + label_offset.get(n, (0, 0.38))[0],
        pos[n][1] + label_offset.get(n, (0, 0.38))[1])
    for n in G.nodes()
}

# --- Step 9: Build the distance text shown on each edge ---
# Displays miles or km depending on what the user chose at the start.
edge_labels = {
    (a, b): f"{d['miles']} mi" if unit == "miles" else f"{d['km']} km"
    for a, b, d in G.edges(data=True)
}

# --- Step 10: Set up the figure (canvas) ---
# A larger figure height gives more vertical room so the title is never cut off.
fig, ax = plt.subplots(figsize=(16, 14))
fig.subplots_adjust(top=0.93)  # Add a small top margin so the title is fully visible

# --- Step 11: Draw the track lines (edges), coloured by MRT line ---
for line, edges in all_edges.items():
    elist = [(a, b) for a, b, _ in edges if G.has_edge(a, b)]
    nx.draw_networkx_edges(G, pos, edgelist=elist,
                           width=4, edge_color=line_colors[line], ax=ax)

# --- Step 12: Draw station dots (nodes) ---
# Interchange stations (served by 2+ lines) get a larger white dot with a dark border
# to make them visually distinct from regular single-line stations.
interchange = {"MacPherson", "Paya Lebar", "Newton", "Bishan"}
regular     = [n for n in G.nodes() if n not in interchange]

# Regular stations: smaller, filled with their line's colour
regular_colors = [line_colors[node_line[n]] for n in regular]
nx.draw_networkx_nodes(G, pos, nodelist=regular,
                       node_size=220, node_color=regular_colors,
                       edgecolors="white", linewidths=1.5, ax=ax)

# Interchange stations: larger white dot with dark outline
nx.draw_networkx_nodes(G, pos, nodelist=list(interchange),
                       node_size=380, node_color="white",
                       edgecolors="#333333", linewidths=2.5, ax=ax)

# --- Step 13: Draw station name labels ---
nx.draw_networkx_labels(G, label_pos, font_size=8, ax=ax)

# --- Step 14: Draw distance labels on each edge ---
# White background box behind each label keeps it readable against coloured lines.
nx.draw_networkx_edge_labels(
    G, pos, edge_labels=edge_labels, font_size=7,
    bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.85),
    ax=ax,
)

# --- Step 15: Add a legend showing which colour belongs to which line ---
legend_handles = [
    plt.Line2D([0], [0], color=line_colors[l], linewidth=3, label=line_labels[l])
    for l in line_colors
]
ax.legend(handles=legend_handles, loc="lower right",
          title="Key", title_fontsize=10, fontsize=9,
          framealpha=0.97, edgecolor="#aaaaaa")

# --- Step 16: Add a title and clean up the axes ---
unit_str = "miles" if unit == "miles" else "km"
ax.set_title(f"Singapore MRT Transport Network  (distances in {unit_str})",
             fontsize=13, fontweight="bold", pad=14)
ax.axis("off")  # Hide the x/y axis lines — they're not meaningful on a map

# --- Step 17: Save the map to a file and display it on screen ---
plt.savefig("singapore_mrt.png", dpi=150, bbox_inches="tight")
plt.show()

# --- Step 18: Print summary statistics about the network ---
total_km    = round(sum(d["km"]    for _, _, d in G.edges(data=True)), 2)
total_miles = round(sum(d["miles"] for _, _, d in G.edges(data=True)), 2)
avg_km      = round(total_km    / G.number_of_edges(), 2)
avg_miles   = round(total_miles / G.number_of_edges(), 2)

print("\n--- Network Statistics ---")
print(f"Total network length : {total_km} km  /  {total_miles} miles")
print(f"Average distance     : {avg_km} km  /  {avg_miles} miles")