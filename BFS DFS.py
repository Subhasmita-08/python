from collections import deque
def bfs(graph,start,target):

    """Breadth-First search to find the shortest path."""
    visited = set()
    queue = deque([(start,[start])])

    while queue:
        current_node, path = queue.popleft()

        if current_node == target:
            return path  # Return the shortest path
        if current_node not in visited:
            visited.add(current_node)
            for neighbor in graph.get(current_node,[]):
                if neighbor not in visited:
                    queue.append((neighbor,path + [neighbor]))
    return "no path found"


def dfs(graph,start,target,visited=None,path=None):
    """Depth first search to find any path."""
    if visited is None:
        visited = set()
    if path is None:
        path = []

    visited.add(start)
    path.append(start)
 