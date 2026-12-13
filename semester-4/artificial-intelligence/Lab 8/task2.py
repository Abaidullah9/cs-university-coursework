from queue import PriorityQueue

graph = {
    0: [(1, 2), (3, 6)],
    1: [(2, 5), (3, 7)],
    2: [(5, 9)],
    3: [(4, 10)],
    4: [(5, 6)],
    5: []
}

heuristic = {
    0: 20,
    1: 16,
    2: 6,
    3: 10,
    4: 4,
    5: 0
}

def search_of_a_star(start, goal):
    pq = PriorityQueue()
    pq.put((heuristic[start], 0, start, [])) 
    visited = set()
    
    while not pq.empty():
        f, g, node, path = pq.get()
        
        if node in visited:
            continue
        
        path = path + [node]
        
        if node == goal:
            return path, g 
        
        visited.add(node)
        
        for neighbor, cost in graph.get(node, []):
            if neighbor not in visited:
                g_of_n = g + cost
                f_of_n = g_of_n + heuristic[neighbor]
                pq.put((f_of_n, g_of_n, neighbor, path))
    
    return None, float('inf')  

start_node = 0
goal_node = 5
path, cost = search_of_a_star(start_node, goal_node)

print(f"A* Path: {path}, Cost: {cost}")
