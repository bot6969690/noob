Q1
import nltk
from nltk.corpus import wordnet
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
nltk.download('punkt')
nltk.download('wordnet')
def lemmatize_text(text):
 lemmatizer = WordNetLemmatizer()
 tokens = word_tokenize(text)
 lemmatized_tokens = [lemmatizer.lemmatize(token, get_pos_tag(token)) for token in
tokens]
 lemmatized_text = ' '.join(lemmatized_tokens)
 return lemmatized_text
def get_pos_tag(word):
 tag = nltk.pos_tag([word])[0][1][0].upper()
 tag_dict = {"J": wordnet.ADJ, "N": wordnet.NOUN, "V": wordnet.VERB, "R":
wordnet.ADV}
 return tag_dict.get(tag, wordnet.NOUN)
# Example usage
input_text = "The cats are running and playing in the garden"
lemmatized_text = lemmatize_text(input_text)
print("Original Text:", input_text)
print("Lemmatized Text:", lemmatized_text)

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


