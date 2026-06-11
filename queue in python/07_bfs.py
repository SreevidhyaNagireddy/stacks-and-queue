from collections import deque

def bfs(graph,start):
    visited = set()
    queue = deque()

    queue.append(start)
    visited.add(start)

    while queue:
        node = queue.popleft()
        print(node,end = " ")
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
graph = [
    [1, 2],    
    [0, 3, 4], 
    [0, 5],    
    [1],      
    [1],     
    [2]        
]
bfs(graph, 0)