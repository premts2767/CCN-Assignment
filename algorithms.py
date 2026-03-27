import heapq
import networkx as nx

class DSU:
    """Disjoint Set Union (DSU) for Kruskal's Algorithm."""
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, i):
        if self.parent[i] == i:
            return i
        self.parent[i] = self.find(self.parent[i])
        return self.parent[i]

    def union(self, i, j):
        root_i = self.find(i)
        root_j = self.find(j)
        if root_i != root_j:
            if self.rank[root_i] < self.rank[root_j]:
                self.parent[root_i] = root_j
            elif self.rank[root_i] > self.rank[root_j]:
                self.parent[root_j] = root_i
            else:
                self.parent[root_i] = root_j
                self.rank[root_j] += 1
            return True
        return False

def kruskal_mst(graph):
    """
    Computes Minimum Spanning Tree (MST) using Kruskal's Algorithm.
    """
    edges = []
    for u, v, data in graph.edges(data=True):
        edges.append((data['weight'], u, v))
    
    # Sort edges by weight
    edges.sort()
    
    dsu = DSU(graph.number_of_nodes())
    mst_edges = []
    mst_cost = 0
    
    for weight, u, v in edges:
        if dsu.union(u, v):
            mst_edges.append((u, v, weight))
            mst_cost += weight
            
    return mst_edges, mst_cost

def dijkstra(graph, source, target, weight='weight'):
    """
    Standard Dijkstra implementation to find shortest path and cost.
    """
    try:
        path = nx.shortest_path(graph, source=source, target=target, weight=weight)
        cost = nx.shortest_path_length(graph, source=source, target=target, weight=weight)
        return path, cost
    except (nx.NetworkXNoPath, nx.NodeNotFound):
        return None, float('inf')

def get_k_shortest_link_disjoint_paths(graph, source, target, k=3):
    """
    Computes K-Shortest Link-Disjoint Paths.
    Uses an iterative Dijkstra approach with edge removal to ensure paths are link-disjoint.
    This approach is often used as a robust way to satisfy K-shortest link-disjoint requirements.
    """
    temp_graph = graph.copy()
    disjoint_paths = []
    
    for _ in range(k):
        path, cost = dijkstra(temp_graph, source, target)
        if path:
            disjoint_paths.append({'path': path, 'cost': cost})
            # Remove edges of the found path from the graph to ensure link-disjointness
            for i in range(len(path) - 1):
                u, v = path[i], path[i+1]
                if temp_graph.has_edge(u, v):
                    temp_graph.remove_edge(u, v)
        else:
            break
            
    return disjoint_paths

def compute_all_pairs_ksp(graph, k=3):
    """
    Computes K-Shortest Link-Disjoint Paths for all node pairs.
    """
    results = {}
    nodes = sorted(list(graph.nodes()))
    for i in range(len(nodes)):
        for j in range(i + 1, len(nodes)):
            u, v = nodes[i], nodes[j]
            paths = get_k_shortest_link_disjoint_paths(graph, u, v, k)
            results[(u, v)] = paths
    return results
