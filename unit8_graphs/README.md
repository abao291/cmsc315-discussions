# Unit 8 Discussion: Breadth-First Search (BFS)

## Overview

This assignment explores graph traversal using Breadth-First Search (BFS).

## Learning Objectives

- Represent graphs using adjacency lists
- Implement BFS
- Use queues in graph traversal
- Analyze graph traversal behavior

## Requirements

1. Create a graph.
2. Perform BFS traversal.
3. Add nodes or edges.
4. Demonstrate edge cases.
5. Analyze BFS behavior.
6. Create a real-world graph example.


## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare BFS and DFS conceptually and describe real-world applications and use cases.


## Implementation Summary

For this assignment, I implemented Breadth-First Search (BFS) in Python using a basketball player connection network as a real-world graph example.

I represented the graph using a dictionary that stored each player and their connections through an adjacency list. Each node represented an individual basketball player, while each edge represented a current or former teammate relationship.

I used Python's `deque` to implement a queue that processed nodes in First-In, First-Out (FIFO) order. I also used a visited set to prevent nodes from being visited multiple times and a list to record the traversal order.

## Graph Structure

I created an undirected graph containing six basketball players with the following connections:

| Player | Connections |
|--------|-------------|
| Player A | Player B, Player C |
| Player B | Player A, Player D, Player E |
| Player C | Player A, Player F |
| Player D | Player B |
| Player E | Player B, Player F |
| Player F | Player C, Player E |

## BFS Traversal

I selected Player A as the starting node and performed BFS traversal.

The original traversal order was:

`A -> B -> C -> D -> E -> F`

The algorithm visited players level by level, exploring direct teammate connections before moving on to indirect connections.

I then added Player G and established a bidirectional connection with Player F.

The updated traversal order was:

`A -> B -> C -> D -> E -> F -> G`

The updated traversal demonstrated how BFS explored additional reachable nodes after the graph was modified.

## Edge Case Testing

I tested five different edge cases to verify that the BFS implementation handled different graph conditions correctly.

- **Different starting node:** Starting from Player C changed the traversal order to C, A, F, B, E, G, D.
- **Disconnected graph:** The algorithm visited only Players A and B because the other group of players was unreachable.
- **Missing starting node:** The algorithm returned an empty list without producing an error.
- **Single-node graph:** The algorithm visited only the starting node because it had no neighbors.
- **Empty graph:** The algorithm returned an empty list because no nodes existed.

All five edge cases produced the expected results.

## Algorithm Analysis

I analyzed how BFS differed from Depth-First Search (DFS) in its traversal strategy and data structure usage.

| Characteristic | BFS | DFS |
|----------------|-----|-----|
| Data structure | Queue | Stack or recursion |
| Traversal strategy | Level by level | Branch by branch |
| Time complexity | O(V + E) | O(V + E) |
| Space complexity | O(V) | O(V) |
| Shortest path in an unweighted graph | Guaranteed | Not guaranteed |

V represented the number of vertices, while E represented the number of edges.

BFS explored neighboring nodes before moving deeper into the graph, while DFS explored individual branches before backtracking.

The visited set prevented repeated visits and allowed BFS to safely traverse a graph containing cycles.

## Real-World Application

I used a basketball player connection network to demonstrate how graph traversal could identify relationships between players.

BFS allowed direct teammate connections to be discovered before indirect connections. This approach could also be extended to determine the shortest connection between two players through their current or former teammates.

DFS could be useful for exploring deeper chains of player relationships across different teams.

## Testing Results

The BFS implementation successfully traversed the original and updated graphs and handled all five edge cases.

The program completed successfully with exit code 0.

