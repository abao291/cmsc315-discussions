"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque


def bfs(graph, start):
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """

    # Return an empty list if the starting node does not exist
    if start not in graph:
        return []

    # Create a set to track visited nodes and prevent revisiting them
    visited = set()

    # Create a queue to process nodes in FIFO order
    queue = deque([start])

    # Mark the starting node as visited
    visited.add(start)

    # Create a list to store the traversal order
    traversal_order = []

    # Continue traversing while the queue contains nodes
    while queue:

        # Remove the first node from the queue
        current = queue.popleft()

        # Add the current node to the traversal order
        traversal_order.append(current)

        # Examine each neighbor of the current node
        for neighbor in graph[current]:

            # Add unvisited neighbors to explore the next level
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    # BFS explores nodes level by level using a queue
    # DFS explores individual branches using a stack or recursion

    # Return the completed traversal order
    return traversal_order


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    print("\n=== GRAPH STRUCTURE ===")

    # Create a basketball player connection network
    # Each node represents an individual basketball player
    # Each edge represents a current or former teammate relationship
    # Connections are bidirectional because teammate relationships are mutual
    graph = {
        "Player A": ["Player B", "Player C"],
        "Player B": ["Player A", "Player D", "Player E"],
        "Player C": ["Player A", "Player F"],
        "Player D": ["Player B"],
        "Player E": ["Player B", "Player F"],
        "Player F": ["Player C", "Player E"]
    }

    # Display each player and their connections
    for player, teammates in graph.items():
        print(f"{player}: {teammates}")

    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    print("\n=== BFS TRAVERSAL ===")

    # Select Player A as the starting node
    start = "Player A"

    # BFS visits direct teammates before indirect connections
    traversal = bfs(graph, start)

    # Display the starting node and traversal order
    print("Starting node:", start)
    print("BFS traversal:", traversal)

    # Add a new player connected to Player F
    graph["Player G"] = ["Player F"]

    # Update Player F to maintain a bidirectional connection
    graph["Player F"].append("Player G")

    print("\nAdded Player G with a connection to Player F")

    # Display the updated graph structure
    print("\nUpdated graph:")

    for player, teammates in graph.items():
        print(f"{player}: {teammates}")

    # Perform BFS again using the updated graph
    updated_traversal = bfs(graph, start)

    # Display the updated traversal order
    print("\nUpdated BFS traversal:", updated_traversal)

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")

    # Edge Case 1: Start from a different node
    # Changing the starting node changes the traversal order
    print("\nEdge Case 1: Different starting node")
    print("Starting node: Player C")
    print("BFS traversal:", bfs(graph, "Player C"))

    # Edge Case 2: Disconnected graph
    # BFS only visits nodes reachable from the starting node
    disconnected_graph = {
        "Player A": ["Player B"],
        "Player B": ["Player A"],
        "Player C": ["Player D"],
        "Player D": ["Player C"]
    }

    print("\nEdge Case 2: Disconnected graph")
    print("Starting node: Player A")
    print("BFS traversal:", bfs(disconnected_graph, "Player A"))

    # Edge Case 3: Missing starting node
    # BFS returns an empty list instead of producing an error
    print("\nEdge Case 3: Missing starting node")
    print("Starting node: Player Z")
    print("BFS traversal:", bfs(graph, "Player Z"))

    # Edge Case 4: Single node graph
    # BFS visits only the starting node because it has no neighbors
    single_node_graph = {
        "Player A": []
    }

    print("\nEdge Case 4: Single node graph")
    print("BFS traversal:", bfs(single_node_graph, "Player A"))

    # Edge Case 5: Empty graph
    # BFS returns an empty list because no nodes exist
    empty_graph = {}

    print("\nEdge Case 5: Empty graph")
    print("BFS traversal:", bfs(empty_graph, "Player A"))



if __name__ == "__main__":
    main()