Q1

# Hangman Game in Python

# The word to guess
word = "HANGMAN".upper()

# To store correct guesses
guessed = ["_"] * len(word)

# Number of attempts
attempts = 7

print("Welcome to Hangman!")
print("Guess the word:", " ".join(guessed))

while attempts > 0 and "_" in guessed:
    ch = input("Enter a letter: ").upper()

    if len(ch) != 1 or not ch.isalpha():
        print("Please enter a single alphabet only.")
        continue

    if ch in word:
        print("Correct guess!")

        # Match and reveal all positions
        for i in range(len(word)):
            if word[i] == ch:
                guessed[i] = ch
    else:
        attempts -= 1
        print("Wrong guess! Attempts left:", attempts)

    print("Word:", " ".join(guessed))

# Final result
if "_" not in guessed:
    print("Congratulations! You guessed the word:", word)
else:
    print("Game over! The word was:", word)

Q2

import heapq
# Graph represented as an adjacency list
graph = {
 'A': {'B': 2, 'E': 3},
 'B': {'A': 2, 'C': 1,'F':9},
 'C': {'B': 1},
 'D': {'E': 6, 'F': 1},
 'E': {'A': 3, 'D': 6},
 'F': {'B': 9, 'D': 1},
}
# Heuristic function (replace with your own heuristic)
heuristic = {
 'A': 11,
 'B': 6,
 'C': 99,
 'D': 1,
 'E': 7,
 'F': 0,
 }
def astar(start, goal):
 priority_queue = [(0, start)]
 visited = set()
 while priority_queue:
 current_cost, current_node = heapq.heappop(priority_queue)
 if current_node == goal:
 return current_cost
 if current_node not in visited:
 visited.add(current_node)
 for neighbor, edge_cost in graph[current_node].items():
 heuristic_cost = heuristic[neighbor]
 total_cost = current_cost + edge_cost + heuristic_cost
 heapq.heappush(priority_queue, (total_cost, neighbor))
 return float('inf') # No path found
if __name__ == "__main__":
 start_vertex = 'A'
 goal_vertex = 'F'
 result_cost = astar(start_vertex, goal_vertex)
 if result_cost != float('inf'):
 print(f"Cost from {start_vertex} to {goal_vertex} using A* algorithm: {result_cost}")
 else:
 print(f"No path found from {start_vertex} to {goal_vertex}.")

