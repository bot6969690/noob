Q1

# Alpha-Beta Pruning in Python

def alphabeta(depth, node_index, is_maximizing, values, alpha, beta, max_depth):
    # If leaf node reached, return its value
    if depth == max_depth:
        return values[node_index]

    if is_maximizing:
        best = float('-inf')

        # Explore 2 child nodes (binary tree)
        for i in range(2):
            val = alphabeta(depth + 1, node_index * 2 + i,
                            False, values, alpha, beta, max_depth)
            best = max(best, val)
            alpha = max(alpha, best)

            # Pruning
            if beta <= alpha:
                break

        return best

    else:  # Minimizing player
        best = float('inf')

        for i in range(2):
            val = alphabeta(depth + 1, node_index * 2 + i,
                            True, values, alpha, beta, max_depth)
            best = min(best, val)
            beta = min(beta, best)

            # Pruning
            if beta <= alpha:
                break

        return best


# Leaf node values (example)
values = [3, 5, 6, 9, 1, 2, 0, -1]

# Maximum depth of the tree = 3 levels (0,1,2,3)
max_depth = 3

print("Optimal value:", alphabeta(0, 0, True, values, float('-inf'), float('inf'), max_depth))

Q2

responses = {
    "hi": "Hello there! How can I help you today?",
    "hello": "Hi! How can I assist you?",
    "hey": "Hey! What can I do for you?",
    "how are you": "I'm just a computer program, but I'm here to help you.",
    "bye": "Goodbye! Have a great day.",
    "exit": "Goodbye! If you have more questions, feel free to come back."
}

# Chatbot function
def chatbot(user_input):
    user_input = user_input.lower()  
    response = responses.get(
        user_input,
        "I'm not sure how to respond to that. Please choose from the predefined inputs. 'hi', 'hello', 'hey', 'how are you', 'bye', 'exit'"
    )
    return response

# Main loop for user interaction
print("Simple Chatbot: Type 'bye' to exit")
while True:
    user_input = input("You: ")
    if user_input.lower() == "bye" or user_input.lower() == "exit":
        print("Simple Chatbot: Goodbye!")
        break
    response = chatbot(user_input)
    print("Simple Chatbot:", response)

