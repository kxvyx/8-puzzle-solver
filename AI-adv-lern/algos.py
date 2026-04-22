from collections import deque

# 1. Breadth-First Search (BFS)
def bfs(graph, start_node, goal_node):
    visited = set()
    queue = deque([[start_node]])
    
    while queue:
        path = queue.popleft()
        node = path[-1]
        
        if node == goal_node:
            return path
        
        if node not in visited:
            visited.add(node)
            for neighbor in graph.get(node, []):
                new_path = list(path)
                new_path.append(neighbor)
                queue.append(new_path)
    return None

# 2. Depth-First Search (DFS)
def dfs(graph, start_node, goal_node):
    visited = set()
    stack = [[start_node]]
    
    while stack:
        path = stack.pop()
        node = path[-1]
        
        if node == goal_node:
            return path
            
        if node not in visited:
            visited.add(node)
            for neighbor in graph.get(node, []):
                new_path = list(path)
                new_path.append(neighbor)
                stack.append(new_path)
    return None

# 3. Iterative Deepening DFS (IDDFS)
def dls(graph, node, goal, depth, path, visited):
    """Helper: Depth Limited Search"""
    path.append(node)
    if node == goal: return True
    if depth <= 0: return False
    
    for neighbor in graph.get(node, []):
        if dls(graph, neighbor, goal, depth - 1, path, visited):
            return True
        path.pop() # Backtrack
    return False

def iddfs(graph, start_node, goal_node, max_depth):
    for depth in range(max_depth):
        path = []
        if dls(graph, start_node, goal_node, depth, path, set()):
            return path
    return None

if __name__ == "__main__":
    my_graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['G'],
    'F': [],
    'G': []
}

start_node = 'A'
goal_node = 'G'
max_search_depth = 5

print("--- BFS Output ---")
print(f"Path found: {bfs(my_graph, start_node, goal_node)}")

print("\n--- DFS Output ---")
print(f"Path found: {dfs(my_graph, start_node, goal_node)}")

print("\n--- IDDFS Output ---")
# We pass the max_search_depth to ensure it doesn't search forever
print(f"Path found: {iddfs(my_graph, start_node, goal_node, max_search_depth)}")