from queue import PriorityQueue

GOAL_STATE = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 0]
]

MOVES = [(0, -1), (0, 1), (-1, 0), (1, 0)] 

def heuristic(state):
    return sum(state[i][j] != GOAL_STATE[i][j] and state[i][j] != 0 for i in range(3) for j in range(3))

def find_empty(state):
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                return i, j

def generate_states(state):
    empty = find_empty(state)
    states = []
    for move in MOVES:
        new_row, new_col = empty[0] + move[0], empty[1] + move[1]
        if 0 <= new_row < 3 and 0 <= new_col < 3:
            new_state = [row[:] for row in state]
            new_state[empty[0]][empty[1]], new_state[new_row][new_col] = new_state[new_row][new_col], 0
            states.append(new_state)
    return states

def a_star(initial):
    open_list = PriorityQueue()
    open_list.put((0, initial))
    came_from = {}
    g_score = {tuple(map(tuple, initial)): 0}
    
    while not open_list.empty():
        _, current = open_list.get()
        current_tuple = tuple(map(tuple, current))

        if current == GOAL_STATE:
            return reconstruct_path(came_from, current_tuple)

        for neighbor in generate_states(current):
            neighbor_tuple = tuple(map(tuple, neighbor))
            g = g_score[current_tuple] + 1
            if neighbor_tuple not in g_score or g < g_score[neighbor_tuple]:
                came_from[neighbor_tuple] = current_tuple
                g_score[neighbor_tuple] = g
                open_list.put((g + heuristic(neighbor), neighbor))

def reconstruct_path(came_from, current):
    path = []
    while current in came_from:
        path.append(current)
        current = came_from[current]
    return path[::-1] + [GOAL_STATE]

def print_state(state):
    for row in state:
        print(row)
    print()

initial_state = [
    [1, 2, 3],
    [4, 0, 6],
    [7, 5, 8]
]

print("Initial State:")
print_state(initial_state)

solution = a_star(initial_state)

if solution:
    print("Solution Path:")
    for state in solution:
        print_state(state)
else:
    print("No solution found.")
