import numpy as np
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt

G = nx.Graph()

edges = [
    ("Mattar",     "MacPherson", "a"),
    ("MacPherson", "Ubi",        "b"),
    ("Ubi",        "Kaki Bukit", "c"),
    ("Aljunied",   "Paya Lebar", "d"),
    ("Paya Lebar", "Eunos",      "e"),
    ("Eunos",      "Kembangan",  "f"),
    ("Tai Seng",   "MacPherson", "g"),
    ("MacPherson", "Paya Lebar", "h"),
    ("Paya Lebar", "Dakota",     "i"),
]

for a, b, label in edges:
    G.add_edge(a, b, label=label)

pos = {
    "MacPherson": ( 0.0,  0.5),
    "Paya Lebar": ( 0.0, -0.5),
    "Mattar":     (-1.2,  0.0),
    "Ubi":        ( 1.0,  1.2),
    "Kaki Bukit": ( 2.0,  1.9),
    "Tai Seng":   (-1.2,  1.5),
    "Dakota":     ( 0.0, -1.6),
    "Aljunied":   (-1.2, -1.0),
    "Eunos":      ( 1.3,  0.0),
    "Kembangan":  ( 2.6,  0.5),
}

label_offset = {
    "MacPherson": (-0.50,  0.0),
    "Paya Lebar": ( 0.50, -0.22),
    "Mattar":     (-0.50,  0.0),
    "Ubi":        ( 0.0,   0.22),
    "Kaki Bukit": ( 0.0,   0.22),
    "Tai Seng":   (-0.50,  0.0),
    "Dakota":     ( 0.12, -0.22),
    "Aljunied":   (-0.50,  0.0),
    "Eunos":      ( 0.0,   0.22),
    "Kembangan":  ( 0.0,   0.22),
}

label_pos = {
    n: (pos[n][0] + label_offset[n][0], pos[n][1] + label_offset[n][1])
    for n in G.nodes()
}

blue_edges   = [("Mattar","MacPherson"), ("MacPherson","Ubi"), ("Ubi","Kaki Bukit")]
green_edges  = [("Aljunied","Paya Lebar"), ("Paya Lebar","Eunos"), ("Eunos","Kembangan")]
orange_edges = [("Tai Seng","MacPherson"), ("MacPherson","Paya Lebar"), ("Paya Lebar","Dakota")]

edge_labels = {(a, b): d["label"] for a, b, d in G.edges(data=True)}

fig, ax = plt.subplots(figsize=(9, 6))

nx.draw_networkx_edges(G, pos, edgelist=blue_edges,   width=3, edge_color="#0072CE", ax=ax)
nx.draw_networkx_edges(G, pos, edgelist=green_edges,  width=3, edge_color="#009645", ax=ax)
nx.draw_networkx_edges(G, pos, edgelist=orange_edges, width=3, edge_color="#FA9E0D", ax=ax)

interchange = {"MacPherson", "Paya Lebar"}
regular     = [n for n in G.nodes() if n not in interchange]

nx.draw_networkx_nodes(G, pos, nodelist=regular,
                       node_size=250, node_color="white",
                       edgecolors="#666666", linewidths=1.5, ax=ax)
nx.draw_networkx_nodes(G, pos, nodelist=list(interchange),
                       node_size=350, node_color="#dddddd",
                       edgecolors="#333333", linewidths=2.0, ax=ax)

nx.draw_networkx_labels(G, label_pos, font_size=9, ax=ax)

nx.draw_networkx_edge_labels(
    G, pos, edge_labels=edge_labels, font_size=9,
    bbox=dict(boxstyle="round,pad=0.1", fc="white", ec="none", alpha=0.8),
    ax=ax,
)

legend_handles = [
    plt.Line2D([0], [0], color="#0072CE", linewidth=3, label="Downtown Line"),
    plt.Line2D([0], [0], color="#009645", linewidth=3, label="East West Line"),
    plt.Line2D([0], [0], color="#FA9E0D", linewidth=3, label="Circle Line"),
]
ax.legend(handles=legend_handles, loc="lower right",
          title="Key", title_fontsize=9, fontsize=8,
          framealpha=0.97, edgecolor="#aaaaaa")

ax.axis("off")
ax.margins(0.18)
plt.tight_layout()
plt.savefig("singapore_mrt_original.png", dpi=150, bbox_inches="tight")
plt.show()