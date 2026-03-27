from topology import create_nsfnet_mesh
from algorithms import kruskal_mst, get_k_shortest_link_disjoint_paths, compute_all_pairs_ksp
from visualization import visualize_network, save_paths_to_file

# =============================================================================
# CONSOLIDATED CONFIGURATION: Change source and target state names here

SOURCE_STATE = "Maharashtra"
TARGET_STATE = "Telangana"

# =============================================================================

def main():
    print("Initializing Mesh Network Topology...")
    G, nodes_dict = create_nsfnet_mesh()
    
    # 1. Compute MST using Kruskal's
    print("Computing Minimum Spanning Tree (MST) using Kruskal's Algorithm...")
    mst_edges, mst_cost = kruskal_mst(G)
    print(f"MST computed with total cost: {mst_cost}")
    
    # 2. Compute K-Shortest Link-Disjoint Paths for all pairs (K=3)
    k = 3
    print(f"Computing {k}-Shortest Link-Disjoint Paths for all pairs...")
    all_pairs_results = compute_all_pairs_ksp(G, k=k)
    
    # 3. Save all paths and costs to file
    save_paths_to_file(all_pairs_results, nodes_dict, "paths_output.txt")
    
    # 4. Prepare visualization based on Configuration
    # Name-to-ID mapping for easy lookup
    name_to_id = {name.lower(): node_id for node_id, name in nodes_dict.items()}
    
    # Resolve source and target IDs from names
    source = name_to_id.get(SOURCE_STATE.lower(), 0) # Default to 0 if not found
    target = name_to_id.get(TARGET_STATE.lower(), 1) # Default to 1 if not found
    
    source_name, target_name = nodes_dict[source], nodes_dict[target]
    k_paths_example = get_k_shortest_link_disjoint_paths(G, source, target, k=k)
    
    # Generate Base Graph (Requested by User)
    print("Generating Base Graph Visualization...")
    from visualization import visualize_base_graph
    visualize_base_graph(G, nodes_dict)
    
    print(f"Visualizing network for path: {source_name} to {target_name}")
    visualize_network(G, mst_edges, k_paths_example, nodes_dict, source_name, target_name)

if __name__ == "__main__":
    main()
