from collections import deque

# ---------------- DFS (Recursive) ---------------
def dfs(node, adj, visited):
    visited[node] = True
    print(node, end=" ")
    
    for neighbor in adj[node]:
        if not visited[neighbor]:
            dfs(neighbor, adj, visited)

# ---------------- BFS (Recursive) ---------------
def recursive_bfs(adj, queue, visited):
    if not queue:
        return
    
    node = queue.popleft()
    print(node, end=" ")
    
    for neighbor in adj[node]:
        if not visited[neighbor]:
            visited[neighbor] = True
            queue.append(neighbor)
    
    recursive_bfs(adj, queue, visited)

# ---------------- Main Program ---------------
V = int(input("Enter number of vertices: "))
E = int(input("Enter number of edges: "))

# Create adjacency list
adj = [[] for _ in range(V)]

print("Enter edges (u v) for undirected graph:")
for _ in range(E):
    u, v = map(int, input().split())
    adj[u].append(v)
    adj[v].append(u)   # Undirected graph

start = int(input("Enter starting node: "))

# -------- DFS -------
visited_dfs = [False] * V
print("\nDFS Traversal:")
dfs(start, adj, visited_dfs)

# -------- BFS -------
visited_bfs = [False] * V
queue = deque()

print("\nBFS Traversal:")
visited_bfs[start] = True
queue.append(start)

recursive_bfs(adj, queue, visited_bfs)
