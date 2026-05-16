# Task 4 – Search & Optimization: BFS and DFS

> **Tool:** Python 3  
> **Topic:** Graph Search Algorithms – Breadth-First Search & Depth-First Search

---

## Files

```
├── Search_Optimisation_bfs_dfs_search.py   # BFS and DFS implementation
└── Search_Optimisation_output.png
└── README.md
```

---

## Graph Used

```
        A
       / \
      B   C
     / \   \
    D   E   F
         \ /
          G  ← Goal
```

| Node | Neighbours |
|------|------------|
| A    | B, C       |
| B    | A, D, E    |
| C    | A, F       |
| D    | B          |
| E    | B, G       |
| F    | C, G       |
| G    | E, F  ← **Goal** |

**Start node:** `A` &nbsp;|&nbsp; **Goal node:** `G`

---

## How to Run

**Requirements:** Python 3.6+ (no extra libraries needed)

```bash
python bfs_dfs_search.py
```

---

## Breadth-First Search (BFS)

BFS explores all neighbours at the current level before going deeper.  
It uses a **Queue (First In, First Out)** and always finds the **shortest path**.

### Search output

```
=== Breadth-First Search (BFS) ===
Start: A  |  Goal: G

Visiting: A  |  Path so far: A
Visiting: B  |  Path so far: A -> B
Visiting: C  |  Path so far: A -> C
Visiting: D  |  Path so far: A -> B -> D
Visiting: E  |  Path so far: A -> B -> E
Visiting: F  |  Path so far: A -> C -> F
Visiting: G  |  Path so far: A -> B -> E -> G

Goal 'G' found!
Path: A -> B -> E -> G
```

---

## Depth-First Search (DFS)

DFS goes as deep as possible along one branch before backtracking.  
It uses a **Stack (Last In, First Out)** and does **not** guarantee the shortest path.

### Search output

```
=== Depth-First Search (DFS) ===
Start: A  |  Goal: G

Visiting: A  |  Path so far: A
Visiting: C  |  Path so far: A -> C
Visiting: F  |  Path so far: A -> C -> F
Visiting: G  |  Path so far: A -> C -> F -> G

Goal 'G' found!
Path: A -> C -> F -> G
```

---

## BFS vs DFS Comparison

| Feature | BFS | DFS |
|---|---|---|
| Data structure | Queue (FIFO) | Stack (LIFO) |
| Strategy | Level by level | Deep branch first |
| Shortest path? | ✅ Yes | ❌ No |
| Path found | `A -> B -> E -> G` (3 edges) | `A -> C -> F -> G` (3 edges) |

---

## Summary Output

```
=== Summary ===
BFS path: A -> B -> E -> G
DFS path: A -> C -> F -> G
```

> Notice that BFS and DFS found **different paths** to the same goal.  
> BFS explored level by level (went through B first), while DFS dove straight down one branch (went through C first).
