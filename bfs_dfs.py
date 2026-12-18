"""BFS and DFS implementation (adjacency list).

Name: Emmanuel Kibet
Adm No: CIT-227-043/2025
Course: BSc. Software Engineering
"""
from collections import deque

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': [],
}


def bfs(graph, start):
    visited = {start}
    queue = deque([start])
    order = []
    while queue:
        u = queue.popleft()          # DEQUEUE
        order.append(u)
        for v in graph[u]:
            if v not in visited:
                visited.add(v)
                queue.append(v)      # ENQUEUE
    return order


def dfs_recursive(graph, u, visited=None, order=None):
    if visited is None:
        visited, order = set(), []
    visited.add(u)
    order.append(u)
    for v in graph[u]:
        if v not in visited:
            dfs_recursive(graph, v, visited, order)
    return order


def dfs_iterative(graph, start):
    visited = set()
    stack = [start]
    order = []
    while stack:
        u = stack.pop()              # POP
        if u not in visited:
            visited.add(u)
            order.append(u)
            for v in reversed(graph[u]):
                if v not in visited:
                    stack.append(v)  # PUSH
    return order


def shortest_path(graph, start, goal):
    """Shortest path in an unweighted graph using BFS."""
    parent = {start: None}
    queue = deque([start])
    while queue:
        u = queue.popleft()
        if u == goal:
            path = []
            while u is not None:
                path.append(u)
                u = parent[u]
            return path[::-1]
        for v in graph[u]:
            if v not in parent:
                parent[v] = u
                queue.append(v)
    return None


if __name__ == "__main__":
    print("BFS:           ", bfs(graph, 'A'))
    print("DFS (recur.):  ", dfs_recursive(graph, 'A'))
    print("DFS (iter.):   ", dfs_iterative(graph, 'A'))
    print("Shortest A->F: ", shortest_path(graph, 'A', 'F'))
