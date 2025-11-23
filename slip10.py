Q1

from itertools import permutations


letters = ('T','W','O','F','U','R')
digits = '0123456789'

# Try all possible digit assignments
for perm in permutations(digits, len(letters)):
    assign = dict(zip(letters, perm))

    # Leading letters cannot be zero
    if assign['T'] == '0' or assign['F'] == '0':
        continue

    # Convert words to numbers
    TWO  = int(assign['T'] + assign['W'] + assign['O'])
    FOUR = int(assign['F'] + assign['O'] + assign['U'] + assign['R'])

    # Check equation
    if TWO + TWO == FOUR:
        print("Solution Found!")
        print("TWO =", TWO)
        print("FOUR =", FOUR)
        print("Mapping:", assign)
        break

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

