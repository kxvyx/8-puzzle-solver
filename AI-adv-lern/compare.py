import time
import sys
from algos import bfs, dfs, iddfs

def compare_algorithms():
    # Example Graph (Tree structure to demonstrate depth)
    #        A
    #      /   \
    #     B     C
    #    / \   / \
    #   D   E F   G
    graph = {
        'A': ['B', 'C'], 'B': ['D', 'E'], 'C': ['F', 'G'],
        'D': [], 'E': [], 'F': [], 'G': []
    }
    start, goal = 'A', 'G'
    
    results = {}

    # Measure BFS
    start_time = time.perf_counter()
    path_bfs = bfs(graph, start, goal)
    results['BFS'] = (time.perf_counter() - start_time, len(path_bfs) if path_bfs else 0)

    # Measure DFS
    start_time = time.perf_counter()
    path_dfs = dfs(graph, start, goal)
    results['DFS'] = (time.perf_counter() - start_time, len(path_dfs) if path_dfs else 0)

    # Measure IDDFS
    start_time = time.perf_counter()
    path_iddfs = iddfs(graph, start, goal, 10)
    results['IDDFS'] = (time.perf_counter() - start_time, len(path_iddfs) if path_iddfs else 0)

    print(f"{'Algorithm':<12} | {'Time (s)':<15} | {'Path Length':<12}")
    print("-" * 45)
    for algo, (exec_time, length) in results.items():
        print(f"{algo:<12} | {exec_time:<15.8f} | {length:<12}")

if __name__ == "__main__":
    compare_algorithms()