
from queue import PriorityQueue

graph = {
    'S': [('A', 3), ('B', 6), ('C', 5)],
    'A': [('D', 9), ('E', 8)],
    'B': [('F', 12), ('G', 14)],
    'C': [('H', 7)],
    'H': [('I', 5), ('J', 6)],
    'I': [('K', 1), ('L', 10), ('M', 2)],
    'D': [], 'E': [], 'F': [], 'G': [], 'J': [], 'K': [], 'L': [], 'M': []
}

heuristic = {
    'A': 356, 'B': 374, 'C': 329, 'D': 244, 'E': 253,
    'F': 178, 'G': 213, 'H': 211, 'I': 123, 'J': 190,
    'K': 178, 'L': 176, 'M': 239
}

def best_first_search(actual_Src, target):
    visited = set()  
    pq = PriorityQueue()  
    pq.put((heuristic.get(actual_Src, 0), actual_Src)) 
    visited.add(actual_Src) 

    while not pq.empty():
        _, u = pq.get() 
        print(u, end=" ")  
        if u == target:
            break

        for v, cost in graph[u]:
            if v not in visited:
                visited.add(v)
                pq.put((heuristic.get(v, float('inf')), v))
    print()

source = 'S'
target = 'I'

best_first_search(source, target)



