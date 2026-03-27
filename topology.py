import networkx as nx

def create_nsfnet_mesh():
    """
    Creates a 14-node mesh network representing Indian states
    with a topology similar to NSFNET.
    """
    G = nx.Graph()
    
    # 14 Indian States as nodes
    nodes = {
        0: "Delhi",
        1: "Maharashtra",
        2: "Karnataka",
        3: "Tamil Nadu",
        4: "West Bengal",
        5: "Telangana",
        6: "Gujarat",
        7: "Rajasthan",
        8: "Uttar Pradesh",
        9: "Punjab",
        10: "Bihar",
        11: "Kerala",
        12: "Madhya Pradesh",
        13: "Haryana"
    }
    
    for node_id, name in nodes.items():
        G.add_node(node_id, name=name)
        
    # NSFNET-like edge structure (0-indexed) with weights (representing distance/cost)
    edges = [
        (0, 1, 1200), (0, 2, 1700), (0, 7, 250),
        (1, 2, 1000), (1, 3, 1300),
        (2, 5, 600),
        (3, 4, 1600), (3, 10, 2000),
        (4, 5, 1400), (4, 6, 1800),
        (5, 9, 1500), (5, 12, 800), (5, 13, 1400),
        (6, 7, 650),
        (7, 8, 600),
        (8, 9, 500),
        (9, 11, 2500),
        (10, 11, 2400), (10, 13, 1100),
        (11, 12, 1400),
        (12, 13, 700)
    ]
    
    for u, v, w in edges:
        G.add_edge(u, v, weight=w)
        
    return G, nodes
