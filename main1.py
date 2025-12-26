import networkx as nx
import matplotlib.pyplot as plt
from tabulate import tabulate

# 1. Створення графа мережі потоків

G = nx.DiGraph()

edges = [
    # Super Source -> Terminals
    ("SS", "T1", 100),
    ("SS", "T2", 100),

    # Terminals -> Warehouses
    ("T1", "S1", 25),
    ("T1", "S2", 20),
    ("T1", "S3", 15),
    ("T2", "S2", 10),
    ("T2", "S3", 15),
    ("T2", "S4", 30),

    # Warehouses -> Shops
    ("S1", "M1", 15), ("S1", "M2", 15), ("S1", "M3", 15),
    ("S2", "M4", 15), ("S2", "M5", 15), ("S2", "M6", 15),
    ("S3", "M7", 15), ("S3", "M8", 15), ("S3", "M9", 15),
    ("S4", "M10", 15), ("S4", "M11", 15),
    ("S4", "M12", 15), ("S4", "M13", 15), ("S4", "M14", 15),

    # Shops -> Super Sink
    ("M1", "TT", 100), ("M2", "TT", 100), ("M3", "TT", 100),
    ("M4", "TT", 100), ("M5", "TT", 100), ("M6", "TT", 100),
    ("M7", "TT", 100), ("M8", "TT", 100), ("M9", "TT", 100),
    ("M10", "TT", 100), ("M11", "TT", 100),
    ("M12", "TT", 100), ("M13", "TT", 100), ("M14", "TT", 100),
]

for u, v, c in edges:
    G.add_edge(u, v, capacity=c)

# 2. Обчислення максимального потоку

flow_value, flow_dict = nx.maximum_flow(G, "SS", "TT")

print(f"\nМаксимальний потік у мережі: {flow_value}\n")

# 3. Таблиця фактичних потоків (Термінал → Магазин)

table = []

for terminal in ["T1", "T2"]:
    for warehouse in G.successors(terminal):
        for shop in G.successors(warehouse):
            flow = flow_dict[warehouse][shop]
            if flow > 0:
                table.append([terminal, shop, flow])

print("Таблиця фактичних потоків:")
print(tabulate(
    table,
    headers=["Термінал", "Магазин", "Фактичний потік"],
    tablefmt="grid"
))

# 4. Візуалізація графа (ФІКСОВАНІ ПОЗИЦІЇ)

pos = {
    "SS": (0, 3),

    "T1": (2, 4),
    "T2": (2, 2),

    "S1": (4, 5),
    "S2": (4, 4),
    "S3": (4, 3),
    "S4": (4, 2),

    "M1": (6, 6), "M2": (6, 5.5), "M3": (6, 5),
    "M4": (6, 4.5), "M5": (6, 4), "M6": (6, 3.5),
    "M7": (6, 3), "M8": (6, 2.5), "M9": (6, 2),
    "M10": (6, 1.5), "M11": (6, 1),
    "M12": (6, 0.5), "M13": (6, 0),
    "M14": (6, -0.5),

    "TT": (8, 3)
}

plt.figure(figsize=(14, 8))

nx.draw(
    G,
    pos,
    with_labels=True,
    node_size=2000,
    node_color="skyblue",
    arrows=True,
    font_size=10,
    font_weight="bold"
)

edge_labels = {
    (u, v): f"{flow_dict[u][v]}/{G[u][v]['capacity']}"
    for u, v in G.edges()
}

nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=8)

plt.title("Логістична мережа з фактичними потоками", fontsize=14)
plt.axis("off")
plt.show()
