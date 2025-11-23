Q1

import random

def f(x):
    return -x**2 + 4*x


def hill_climbing():
   
    current_x = random.uniform(-10, 10)
    step_size = 0.01

    while True:
        current_value = f(current_x)

        
        left_x = current_x - step_size
        right_x = current_x + step_size

        left_value = f(left_x)
        right_value = f(right_x)

       
        if left_value > current_value:
            current_x = left_x
        elif right_value > current_value:
            current_x = right_x
        else:
            
            break

    return current_x, f(current_x)


maximum_x, maximum_value = hill_climbing()
print("Maximum at x =", round(maximum_x, 4))
print("Maximum value f(x) =", round(maximum_value, 4))

Q2


graph = {
    '1': ['2', '3'],
    '2': ['4', '5'],
    '3': ['6', '7'],
    '4': [],
    '5': [],
    '6': [],
    '7': []
}


def dfs(graph, start, goal, visited=None):
    if visited is None:
        visited = []

    visited.append(start)
    print(start, end=" ")

    if start == goal:
        return True  

    for neighbor in graph[start]:
        if neighbor not in visited:
            if dfs(graph, neighbor, goal, visited):
                return True

    return False

start_node = '1'
goal_node = '7'

print("DFS Traversal Order:")
found = dfs(graph, start_node, goal_node)

if found:
    print("\nGoal node", goal_node, "found!")
else:
    print("\nGoal node not found.")


