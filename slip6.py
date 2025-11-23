Q1

import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
nltk.download('punkt')
nltk.download('stopwords')
def remove_stop_words(file_path):
 with open(file_path, 'r') as file:
 passage = file.read()
 stop_words = set(stopwords.words('english'))
 tokens = word_tokenize(passage)
 filtered_tokens = [word for word in tokens if word.lower() not in stop_words]
 filtered_text = ' '.join(filtered_tokens)
 return filtered_text
# Example usage
file_path = 'path/to/your/textfile.txt' # Replace with the actual path to your text fileresult_text = remove_stop_words(file_path)
print("Original Passage:")
with open(file_path, 'r') as file:
 print(file.read())
print("\nPassage after removing stop words:")
print(result_text)

Q2

from collections import deque
graph = {
    '1': ['2', '3'],
    '2': ['1', '4', '5'],
    '3': ['1', '6', '7'],
    '4': ['2', '8'],
    '5': ['2', '8'],
    '6': ['3', '8'],
    '7': ['3', '8'],
    '8': ['4', '5', '6', '7']
}

def bfs(graph, start, goal):
    visited = set()
    queue = deque([start])

    print("BFS Traversal Order:")

    while queue:
        node = queue.popleft()

        if node not in visited:
            print(node, end=" ")
            visited.add(node)

            if node == goal:
                print("\nGoal node", goal, "found!")
                return

            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)

    print("\nGoal node not found.")

start_node = '1'
goal_node = '8'

bfs(graph, start_node, goal_node)
