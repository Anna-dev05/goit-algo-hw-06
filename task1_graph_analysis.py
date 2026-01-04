import networkx as nx
import matplotlib.pyplot as plt


def build_city_transport_graph() -> nx.Graph:
    """
    Модель "транспортної мережі": вузли — станції/зупинки, ребра — прямі з'єднання.
    (Наближено до реальної: лінійні гілки + пересадочні вузли.)
    """
    G = nx.Graph()

    stations = [
        "Central", "Museum", "River", "Stadium", "Airport",
        "OldTown", "University", "TechPark", "Mall",
        "WestEnd", "Park", "Harbor"
    ]
    G.add_nodes_from(stations)

    edges = [
        # Лінія 1
        ("Airport", "Stadium"),
        ("Stadium", "River"),
        ("River", "Central"),
        ("Central", "Museum"),
        ("Museum", "OldTown"),

        # Лінія 2
        ("WestEnd", "Park"),
        ("Park", "Central"),
        ("Central", "University"),
        ("University", "TechPark"),
        ("TechPark", "Mall"),

        # Лінія 3 / відгалуження
        ("Harbor", "River"),
        ("River", "OldTown"),
    ]
    G.add_edges_from(edges)
    return G


def analyze_graph(G: nx.Graph) -> None:
    print("=== Основні характеристики графа ===")
    print(f"Кількість вершин (nodes): {G.number_of_nodes()}")
    print(f"Кількість ребер (edges): {G.number_of_edges()}")

    degrees = dict(G.degree())
    print("\nСтупені вершин (degree):")
    for node, deg in sorted(degrees.items(), key=lambda x: (-x[1], x[0])):
        print(f"  {node:10} -> {deg}")

    print("\nВершини з найбільшим ступенем (хаби):")
    max_deg = max(degrees.values())
    hubs = [n for n, d in degrees.items() if d == max_deg]
    print(f"  max degree = {max_deg}, hubs = {hubs}")

    print("\nЧи зв'язний граф?:", nx.is_connected(G))


def visualize_graph(G: nx.Graph) -> None:
    plt.figure(figsize=(10, 6))
    pos = nx.spring_layout(G, seed=42) 
    nx.draw(
        G, pos,
        with_labels=True,
        node_size=1600,
        font_size=9,
        width=2
    )
    plt.title("City Transport Network (undirected)")
    plt.tight_layout()
    plt.show()


def main():
    G = build_city_transport_graph()
    analyze_graph(G)
    visualize_graph(G)


if __name__ == "__main__":
    main()
