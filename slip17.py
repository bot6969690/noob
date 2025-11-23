Q1

def hill_climbing(function, initial_guess, step_size, max_iterations):
 current_solution = initial_guess
 current_value = function(current_solution)
 for _ in range(max_iterations):
 neighbor = current_solution + step_size
 neighbor_value = function(neighbor)
 if neighbor_value > current_value:
 current_solution = neighbor
 current_value = neighbor_value
 else:
 break
 return current_solution, current_value
# Example mathematical function (you can replace this with your own function)
def example_function(x):
 return -(x - 2) ** 2 + 5
if __name__ == "__main__":
 # Example usage:
 initial_guess = 0 # Initial guess for the maximum
 step_size = 0.1 # Step size for climbing
 max_iterations = 100 # Maximum number of iterations
 result_solution, result_value = hill_climbing(example_function, initial_guess,
step_size, max_iterations)
 print(f"Maximum Solution: {result_solution}")
 print(f"Maximum Value: {result_value}")

 Q2


 # A* Algorithm in Python

from queue import PriorityQueue

# Graph: adjacency list with edge costs
graph = {
    'A': {'B': 1, 'C': 4, 'D': 2},
    'B': {'E': 5},
    'C': {'F': 2},
    'D': {'G': 7},
    'E': {'G': 3},
    'F': {'G': 3},
    'G': {}
}

# Heuristic values (example)
h = {
    'A': 10,
    'B': 8,
    'C': 5,
    'D': 7,
    'E': 3,
    'F': 1,
    'G': 0
}

def a_star(start, goal):
    pq = PriorityQueue()

    pq.put((0, start))       # (f-score, node)
    visited = set()
    g_score = {node: float('inf') for node in graph}
    g_score[start] = 0
    parent = {start: None}

    while not pq.empty():
        f, current = pq.get()

        if current in visited:
            continue

        visited.add(current)

        if current == goal:
            break

        for neighbor in graph[current]:
            cost = graph[current][neighbor]
            temp_g = g_score[current] + cost

            if temp_g < g_score[neighbor]:
                g_score[neighbor] = temp_g
                f_score = temp_g + h[neighbor]  # f = g + h
                pq.put((f_score, neighbor))
                parent[neighbor] = current

    # Reconstruct path
    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = parent[node]
    path.reverse()

    return path, g_score[goal]



start = 'A'
goal = 'G'

path, cost = a_star(start, goal)

print("A* Path:", " → ".join(path))
print("Total Cost:", cost)
