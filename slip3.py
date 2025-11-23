Q1

punctuations = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''

input_str = input("Enter a string: ")

result = ""
for char in input_str:
    if char not in punctuations:
        result += char

print("\nString without punctuations:")
print(result)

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


