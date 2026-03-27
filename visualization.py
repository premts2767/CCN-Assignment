import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.lines import Line2D

def draw_refined_edge_labels(G, pos, ax=None):
    """
    Helper function to draw edge labels (weights) with specific shifts to avoid overlaps.
    """
    edge_labels = nx.get_edge_attributes(G, 'weight')
    
    # Define shift groups for specific edges to prevent visual overlap
    # Group 1: Shift significantly left/start (0.2)
    shift_left = {
        (10, 11): edge_labels.pop((10, 11), None), 
        (3, 4): edge_labels.pop((3, 4), None),
        (0, 1): edge_labels.pop((0, 1), None)
    }
    # Group 2: Shift significantly right/end (0.8)
    shift_right = {
        (5, 13): edge_labels.pop((5, 13), None), 
        (2, 5): edge_labels.pop((2, 5), None),
        (0, 7): edge_labels.pop((0, 7), None)
    }
    
    # Filter out None values in case an edge is missing (should not happen in this topology)
    shift_left = {k: v for k, v in shift_left.items() if v is not None}
    shift_right = {k: v for k, v in shift_right.items() if v is not None}
    
    # Draw standard labels (remaining in edge_labels) at the center (0.5)
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=9, label_pos=0.5, ax=ax)
    
    # Draw shifted labels
    nx.draw_networkx_edge_labels(G, pos, edge_labels=shift_left, font_size=9, label_pos=0.2, ax=ax)
    nx.draw_networkx_edge_labels(G, pos, edge_labels=shift_right, font_size=9, label_pos=0.8, ax=ax)

def visualize_network(G, mst_edges, k_paths, nodes_dict, source_name, target_name):
    """
    Plots the network with MST and a set of K-shortest paths side-by-side.
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(24, 12))
    
    # Consistent layout for both subplots
    pos = nx.spring_layout(G, k=2.5, iterations=100, seed=42)
    labels = {node_id: name for node_id, name in nodes_dict.items()}
    
    # --- Subplot 1: MST ---
    ax1.set_title(f"1. Minimum Spanning Tree (Total Cost)", fontsize=16, pad=20)
    # Background edges
    nx.draw_networkx_edges(G, pos, edge_color='#BBBBBB', width=1.0, alpha=0.4, ax=ax1)
    # MST edges
    mst_edges_list = [(u, v) for u, v, w in mst_edges]
    nx.draw_networkx_edges(G, pos, edgelist=mst_edges_list, edge_color='deepskyblue', 
                           width=5, alpha=0.8, ax=ax1)
    # Nodes and Labels
    nx.draw_networkx_nodes(G, pos, node_size=1000, node_color='skyblue', alpha=0.9, ax=ax1)
    nx.draw_networkx_labels(G, pos, labels=labels, font_size=9, font_weight='bold', ax=ax1)
    # Refined Edge Labels
    draw_refined_edge_labels(G, pos, ax=ax1)
    
    # MST Legend - Moved to bottom to avoid node overlap
    mst_handle = [Line2D([0], [0], color='deepskyblue', lw=5, label='MST')]
    ax1.legend(handles=mst_handle, loc='upper center', bbox_to_anchor=(0.5, -0.05), fontsize=12)
    ax1.axis('off')

    # --- Subplot 2: K-Shortest Paths ---
    ax2.set_title(f"2. {len(k_paths)}-Shortest Link-Disjoint Paths ({source_name} to {target_name})", fontsize=16, pad=20)
    # Background edges
    nx.draw_networkx_edges(G, pos, edge_color='#BBBBBB', width=1.0, alpha=0.4, ax=ax2)
    # K-Shortest Paths (curved)
    colors = ['red', 'green', 'orange']
    path_handles = []
    for idx, path_data in enumerate(k_paths):
        path = path_data['path']
        cost = path_data['cost']
        path_edges = [(path[i], path[i+1]) for i in range(len(path)-1)]
        rad = 0.1 * (idx + 1)
        nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color=colors[idx % len(colors)],
                               width=2.0, connectionstyle=f"arc3,rad={rad}", 
                               arrows=True, ax=ax2)
        path_handles.append(Line2D([0], [0], color=colors[idx % len(colors)], lw=2, 
                                   label=f"Path {idx+1} [Cost: {cost}]"))
        
    # Nodes and Labels
    nx.draw_networkx_nodes(G, pos, node_size=1000, node_color='skyblue', alpha=0.9, ax=ax2)
    nx.draw_networkx_labels(G, pos, labels=labels, font_size=9, font_weight='bold', ax=ax2)
    # Refined Edge Labels
    draw_refined_edge_labels(G, pos, ax=ax2)
    
    # Paths Legend - Moved to bottom to avoid node overlap
    ax2.legend(handles=path_handles, loc='upper center', bbox_to_anchor=(0.5, -0.05), fontsize=12, ncol=3)
    ax2.axis('off')

    plt.suptitle(f"Network Analysis: MST vs. Link-Disjoint Shortest Paths\nTopology: NSFNET-like Indian States Mesh", fontsize=20, y=0.98)
    # Adjusting for bottom legends
    plt.tight_layout(rect=[0, 0.08, 1, 0.95])
    
    # Save the consolidated graph
    plt.savefig("latest_graph.png", dpi=300, bbox_inches='tight')
    print("Latest consolidated graph visualization saved to latest_graph.png")
    
    plt.show()

def visualize_base_graph(G, nodes_dict):
    """
    Plots the basic network structure with only nodes and edge weights (distances).
    """
    plt.figure(figsize=(16, 12))
    # Consistent layout for comparison if needed
    pos = nx.spring_layout(G, k=2.5, iterations=100, seed=42)
    
    # 1. Draw all edges with weights
    nx.draw_networkx_edges(G, pos, edge_color='#555555', width=1.5, alpha=0.7)
    
    # 2. Draw Nodes
    nx.draw_networkx_nodes(G, pos, node_size=1200, node_color='skyblue', alpha=0.9)
    
    # 3. Node Labels (State Names)
    labels = {node_id: name for node_id, name in nodes_dict.items()}
    nx.draw_networkx_labels(G, pos, labels=labels, font_size=10, font_weight='bold')
    
    # 4. Edge weights (Distances) using refined helper
    draw_refined_edge_labels(G, pos)
    
    plt.title("Indian States Mesh Network: Base Topology with Distances", fontsize=14)
    plt.axis('off')
    plt.tight_layout()
    
    # Save as a separate PNG
    plt.savefig("base_graph.png", dpi=300, bbox_inches='tight')
    print("Base graph visualization saved to base_graph.png")
    
    plt.show()

def save_paths_to_file(results, nodes_dict, filename="paths_output.txt"):
    """
    Saves all paths and costs for all node pairs into a text file,
    formatted with Node IDs for clarity.
    """
    with open(filename, 'w') as f:
        f.write("K-Shortest Link-Disjoint Paths for All Node Pairs (K=3)\n")
        f.write("="*60 + "\n\n")
        
        for (u, v), paths in results.items():
            u_name, v_name = nodes_dict[u], nodes_dict[v]
            f.write(f"Node {u} ({u_name}) to Node {v} ({v_name}):\n")
            if not paths:
                f.write("  No paths found.\n")
            for idx, p_info in enumerate(paths):
                # Routing with both ID and Name
                routing = " -> ".join([f"Node {node}({nodes_dict[node]})" for node in p_info['path']])
                f.write(f"  Path {idx+1} [Cost: {p_info['cost']}]: {routing}\n")
            f.write("-" * 80 + "\n")
    print(f"Paths and costs saved to {filename}")
