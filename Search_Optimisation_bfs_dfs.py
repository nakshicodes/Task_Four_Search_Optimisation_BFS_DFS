"""

TASK FOUR - Search and Optimization

Program  : Breadth-First Search (BFS) and Depth-First Search (DFS)
Purpose  : Traverse a graph and find a path from an initial node to a goal.
           Both algorithms output the full search path taken.

GRAPH USED (undirected):
          A
        /   \
       B     C
      / \     \
     D   E     F
          \   /
           G

Edges: A-B, A-C, B-D, B-E, C-F, E-G, F-G

"""

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'G'],
    'F': ['C', 'G'],
    'G': ['E', 'F']
}


# BREADTH-FIRST SEARCH (BFS)
# - Uses a Queue (First In, First Out)
# - Explores neighbours level by level
# - Always finds the SHORTEST path

def bfs(graph, start, goal):

    # The queue holds paths (lists of nodes), not just single nodes
    queue = [[start]]

    # Keep track of visited nodes so we don't repeat them
    visited = []

    print("=== Breadth-First Search (BFS) ===")
    print(f"Start: {start}  |  Goal: {goal}")
    print()

    while queue:

        # Take the first path from the front of the queue
        path = queue.pop(0)

        # The current node is the last node in the path
        current = path[-1]

        # Skip this node if already visited
        if current in visited:
            continue

        # Mark node as visited
        visited.append(current)
        print(f"Visiting: {current}  |  Path so far: {' -> '.join(path)}")

        # Check if we reached the goal
        if current == goal:
            print()
            print(f"Goal '{goal}' found!")
            print(f"Path: {' -> '.join(path)}")
            return path

        # Add each unvisited neighbour as a new extended path
        for neighbour in graph[current]:
            if neighbour not in visited:
                new_path = path + [neighbour]
                queue.append(new_path)   # add to the END of the queue

    print("Goal not found.")
    return None


# DEPTH-FIRST SEARCH (DFS)
# - Uses a Stack (Last In, First Out)
# - Explores one branch as deep as possible before backtracking
# - Does NOT guarantee the shortest path

def dfs(graph, start, goal):

    # The stack holds paths (lists of nodes)
    stack = [[start]]

    # Keep track of visited nodes so we don't repeat them
    visited = []

    print("=== Depth-First Search (DFS) ===")
    print(f"Start: {start}  |  Goal: {goal}")
    print()

    while stack:

        # Take the last path from the top of the stack
        path = stack.pop()

        # The current node is the last node in the path
        current = path[-1]

        # Skip this node if already visited
        if current in visited:
            continue

        # Mark node as visited
        visited.append(current)
        print(f"Visiting: {current}  |  Path so far: {' -> '.join(path)}")

        # Check if we reached the goal
        if current == goal:
            print()
            print(f"Goal '{goal}' found!")
            print(f"Path: {' -> '.join(path)}")
            return path

        # Add each unvisited neighbour as a new extended path
        for neighbour in graph[current]:
            if neighbour not in visited:
                new_path = path + [neighbour]
                stack.append(new_path)   # add to the TOP of the stack

    print("Goal not found.")
    return None


# MAIN - Run both searches on the same graph

start_node = 'A'
goal_node  = 'G'

# Run BFS
bfs_result = bfs(graph, start_node, goal_node)
print()

# Run DFS
dfs_result = dfs(graph, start_node, goal_node)
print()

# Summary
print("Summary: ")
print(f"BFS path: {' -> '.join(bfs_result)}")
print(f"DFS path: {' -> '.join(dfs_result)}")