Q1

def print_board(board):
 for row in board:
 print(" | ".join(row))
 print("-" * 9)


 def check_win(board, player):
 for i in range(3):
 if all(board[i][j] == player for j in range(3)): # Check rows
 return True
 if all(board[j][i] == player for j in range(3)): # Check columns
 return True
 if all(board[i][i] == player for i in range(3)) or all(board[i][2 - i] == player for i in
range(3)): 
 return True
 return False

 
 def check_draw(board):
 return all(cell != " " for row in board for cell in row)

 
 def main():
 board = [[" " for _ in range(3)] for _ in range(3)]
 player = "X"
 win = False

 print("Tic-Tac-Toe Game:")
 print_board(board)

 while not win and not check_draw(board):
 print(f"Player {player}, enter your move (row and column):")
 row, col = map(int, input().split())

 if 1 <= row <= 3 and 1 <= col <= 3 and board[row - 1][col - 1] == " ":
 board[row - 1][col - 1] = player
 win = check_win(board, player)
 player = "O" if player == "X" else "X"
 print_board(board)
 else:
 print("Invalid move. Try again.")

 if win:
 print(f"Player {player} wins!")
 else:
 print("It's a draw!")

 if __name__ == "__main__":
 main()

 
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
