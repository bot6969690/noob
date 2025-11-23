Q1

# Tower of Hanoi in Python

def tower_of_hanoi(n, source, auxiliary, destination):
    if n == 1:
        print("Move disk 1 from", source, "to", destination)
        return
    
    tower_of_hanoi(n - 1, source, destination, auxiliary)
    print("Move disk", n, "from", source, "to", destination)
    tower_of_hanoi(n - 1, auxiliary, source, destination)


# Main Program
n = int(input("Enter number of disks: "))

print("\nSequence of moves:")
tower_of_hanoi(n, 'A', 'B', 'C')

Q2


# Cryptarithmetic: SEND + MORE = MONEY

from itertools import permutations

# Unique letters
letters = "SENDMOREY"

# Try all digit permutations
for p in permutations(range(10), len(letters)):
    s, e, n, d, m, o, r, y = p

    # S and M cannot be zero (leading letters)
    if s == 0 or m == 0:
        continue

    # Form the numbers SEND, MORE, MONEY
    send  = 1000*s + 100*e + 10*n + d
    more  = 1000*m + 100*o + 10*r + e
    money = 10000*m + 1000*o + 100*n + 10*e + y

    # Check the equation
    if send + more == money:
        print("SEND :", send)
        print("MORE :", more)
        print("MONEY:", money)
        print("Solution:")
        print({"S":s,"E":e,"N":n,"D":d,"M":m,"O":o,"R":r,"Y":y})
        break
