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

def best_first_search(actual_Src, target):
    visited = set()  
    pq = PriorityQueue()  
    pq.put((0, actual_Src)) 
    visited.add(actual_Src) 

    while not pq.empty():
        _, u = pq.get() 
        print(u, end=" ")  
        if u == target:
            break

        for v, cost in graph[u]:
            if v not in visited:
                visited.add(v)
                pq.put((cost, v))
    print()


source = 'S'
target = 'I'

best_first_search(source, target)