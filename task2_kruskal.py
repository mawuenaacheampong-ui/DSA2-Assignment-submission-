import matplotlib.pyplot as plt
import networkx as nx


def find(parent, node):
    while parent[node] != node:
        parent[node] = parent[parent[node]]
        node = parent[node]
    return node


def MyMinimumSpanningTree(Graph):
    
    print("Algorithm: Kruskal's algorithm")
    mst = nx.Graph()
    mst.add_nodes_from(Graph.nodes())
    parent = {node: node for node in Graph.nodes()}
    edges = sorted(Graph.edges(data="weight"), key=lambda edge: edge[2])
    print("Edges sorted by weight:", [(u, v, w) for u, v, w in edges])
    total = 0
    for u, v, w in edges:
        root_u = find(parent, u)
        root_v = find(parent, v)
        if root_u != root_v:
            parent[root_u] = root_v
            mst.add_edge(u, v, weight=w)
            total += w
            print("ADD   ", (u, v), "weight", w, "| total weight so far:", total)
        else:
            print("SKIP  ", (u, v), "weight", w, "| would make a cycle")
    print("Done: the MST has", mst.number_of_edges(), "edges (nodes - 1) and total weight", total)
    return mst


MyMinimumSpannigTree = MyMinimumSpanningTree


def draw(Graph, title, filename, positions, highlight=None):
    plt.figure(figsize=(6, 5))
    nx.draw_networkx_nodes(Graph, positions, node_color="#9ecae1", node_size=900)
    nx.draw_networkx_labels(Graph, positions, font_size=12, font_weight="bold")
    nx.draw_networkx_edges(Graph, positions, width=1.5, edge_color="gray")
    if highlight is not None:
        nx.draw_networkx_edges(Graph, positions, edgelist=highlight.edges(), width=3.5, edge_color="green")
    labels = nx.get_edge_attributes(Graph, "weight")
    nx.draw_networkx_edge_labels(Graph, positions, edge_labels=labels, font_size=10, label_pos=0.3)
    plt.title(title)
    plt.axis("off")
    plt.tight_layout()
    plt.savefig(filename, dpi=150)
    plt.show()


def make_graph(edge_list):
    G = nx.Graph()
    G.add_weighted_edges_from(edge_list)
    return G


GRAPHS = [
    ("Graph 1", [("A", "B", 4), ("A", "C", 8), ("A", "D", 10), ("B", "C", 2), ("B", "E", 7),
                 ("B", "F", 9), ("C", "D", 5), ("C", "F", 11), ("D", "E", 1), ("D", "F", 6),
                 ("E", "F", 3)]),
    ("Graph 2", [("P", "Q", 6), ("P", "R", 3), ("P", "S", 9), ("Q", "R", 4), ("Q", "T", 8),
                 ("R", "S", 2), ("R", "T", 7), ("S", "T", 5)]),
    ("Graph 3", [("1", "2", 12), ("1", "3", 5), ("2", "3", 9), ("2", "4", 3), ("3", "4", 7),
                 ("3", "5", 1), ("4", "6", 8), ("5", "6", 4), ("5", "7", 10), ("6", "7", 2)]),
]


def main():
    for number, (name, edge_list) in enumerate(GRAPHS, start=1):
        print("\n" + "=" * 60)
        print(name)
        print("=" * 60)
        G = make_graph(edge_list)
        print("Nodes:", G.number_of_nodes(), "| Edges:", G.number_of_edges(), "| Connected:", nx.is_connected(G))
        positions = nx.circular_layout(G)
        draw(G, name + " (original)", "graph" + str(number) + "_original.png", positions)
        mst = MyMinimumSpanningTree(G)
        print("Final MST edges:", list(mst.edges(data="weight")))
        print("Final MST total weight:", mst.size(weight="weight"))
        reference = nx.minimum_spanning_tree(G, algorithm="kruskal")
        print("Check against NetworkX (for checking only): total weight",
              reference.size(weight="weight"),
              "| same total as mine:", reference.size(weight="weight") == mst.size(weight="weight"))
        draw(mst, name + " - Minimum Spanning Tree", "graph" + str(number) + "_mst.png", positions, highlight=mst)


if __name__ == "__main__":
    main()
