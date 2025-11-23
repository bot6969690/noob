Q1


sentence = input("Enter a sentence: ")

words = sentence.split()


words.sort()


print("Sorted sentence:")
print(" ".join(words))


Q2



from itertools import permutations


letters = "CROSADNGE"   

for p in permutations(range(10), len(letters)):
    C, R, O, S, A, D, N, G, E = p

    
    if C == 0 or R == 0 or D == 0:
        continue


    CROSS  = 1000
