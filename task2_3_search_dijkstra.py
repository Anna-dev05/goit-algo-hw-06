import networkx as nx
from collections import deque
import heapq


def build_weighted_city_transport_graph() -> nx.Graph:
    """
    Той самий граф, але з вагами ребер (умовно: час у хвилинах або відстань).
    """
    G = nx.Graph()

    edges_with_weights = [
        # Лінія 1
        ("Airport", "Stadium", 8),
        ("Stadium", "River", 6),
        ("River", "Central", 5),
        ("Central", "Museum", 4),
        ("Museum", "OldTown", 6),

        # Лінія 2
        ("WestEnd", "Park", 5),
        ("Park", "Central", 7),
        ("Central", "University", 3),
        ("University", "TechPark", 4),
        ("TechPark", "Mall", 6),

        # Лінія 3 / відгалуження
        ("Harbor", "River", 4),
        ("River", "OldTown", 7),
    ]

    for u, v, w in edges_with_weights:
        G.add_edge(u, v, weight=w)

    return G


# -------------------------
# BFS/DFS пошук шляху (своя реалізація)
# -------------------------
def bfs_path(G: nx.Graph, start: str, goal: str):
    """
    BFS знаходить шлях з мінімальною кількістю ребер (кроків), якщо граф незважений.
    """
    queue = deque([start])
    parent = {start: None}

    while queue:
        node = queue.popleft()
        if node == goal:
            break

        for neighbor in G.neighbors(node):
            if neighbor not in parent:
                parent[neighbor] = node
                queue.append(neighbor)

    if goal not in parent:
        return None

    path = []
    cur = goal
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    return list(reversed(path))


def dfs_path(G: nx.Graph, start: str, goal: str):
    """
    DFS не гарантує найкоротший шлях. Результат залежить від порядку обходу сусідів.
    """
    stack = [start]
    parent = {start: None}

    while stack:
        node = stack.pop()
        if node == goal:
            break

        neighbors = sorted(G.neighbors(node), reverse=True)
        for neighbor in neighbors:
            if neighbor not in parent:
                parent[neighbor] = node
                stack.append(neighbor)

    if goal not in parent:
        return None

    path = []
    cur = goal
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    return list(reversed(path))


# -------------------------
# Дейкстра (своя реалізація) — найкоротший шлях за вагами
# -------------------------
def dijkstra(G: nx.Graph, start: str):
    """
    Повертає:
    dist: найкороткі відстані від start до всіх
    prev: попередники для відновлення шляху
    """
    dist = {node: float("inf") for node in G.nodes}
    prev = {node: None for node in G.nodes}
    dist[start] = 0

    pq = [(0, start)]
    visited = set()

    while pq:
        cur_dist, u = heapq.heappop(pq)
        if u in visited:
            continue
        visited.add(u)

        for v in G.neighbors(u):
            w = G[u][v].get("weight", 1)
            nd = cur_dist + w
            if nd < dist[v]:
                dist[v] = nd
                prev[v] = u
                heapq.heappush(pq, (nd, v))

    return dist, prev


def reconstruct_path(prev: dict, start: str, goal: str):
    if start == goal:
        return [start]
    if prev[goal] is None:
        return None

    path = []
    cur = goal
    while cur is not None:
        path.append(cur)
        cur = prev[cur]
    path.reverse()

    return path if path and path[0] == start else None


def all_pairs_dijkstra(G: nx.Graph):
    """
    Для кожної вершини запускаємо Дейкстру (підходить для невеликого графа).
    """
    all_dist = {}
    all_paths = {}

    for s in G.nodes:
        dist, prev = dijkstra(G, s)
        all_dist[s] = dist
        all_paths[s] = {t: reconstruct_path(prev, s, t) for t in G.nodes}

    return all_dist, all_paths


def path_weight(G: nx.Graph, path):
    if not path or len(path) == 1:
        return 0
    total = 0
    for i in range(len(path) - 1):
        total += G[path[i]][path[i + 1]].get("weight", 1)
    return total


def main():
    G = build_weighted_city_transport_graph()

    start, goal = "Airport", "Mall"

    # ---- Task 2: BFS vs DFS ----
    bfs = bfs_path(G, start, goal)
    dfs = dfs_path(G, start, goal)

    print("=== Task 2: BFS vs DFS ===")
    print(f"Start: {start} -> Goal: {goal}")
    print("BFS path:", bfs)
    print("DFS path:", dfs)

    print("\nПояснення:")
    print("- BFS знаходить шлях з мінімальною кількістю кроків (ребер).")
    print("- DFS йде 'вглиб' і шлях залежить від порядку перегляду сусідів, тому може бути іншим і не найкоротшим.")

    # ---- Task 3: Dijkstra ----
    print("\n=== Task 3: Dijkstra shortest paths ===")
    dist, prev = dijkstra(G, start)
    shortest = reconstruct_path(prev, start, goal)

    print("Dijkstra path:", shortest)
    print("Dijkstra distance (sum weights):", dist[goal])
    print("Weight check:", path_weight(G, shortest))

    all_dist, _ = all_pairs_dijkstra(G)
    print("\nНайкоротші відстані від Central до всіх:")
    for node, d in sorted(all_dist["Central"].items(), key=lambda x: x[1]):
        print(f"  Central -> {node:10}: {d}")


if __name__ == "__main__":
    main()
