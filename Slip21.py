Q1

import string
def remove_punctuation(input_string):
 return ''.join(char for char in input_string if char not in string.punctuation)
if __name__ == "__main__":
 input_string = "Hello, world! This is an example string."
 result = remove_punctuation(input_string)
 print("Original String:", input_string)
 print("String without Punctuation:", result)

 Q2

from itertools import permutations
def is_solution(mapping):
 go = mapping['G'] * 10 + mapping['O']
 to = mapping['T'] * 10 + mapping['O']
 out = mapping['O'] * 100 + mapping['U'] * 10 + mapping['T']
 return go + to == out
def solve_cryptarithmetic():
 for p in permutations(range(10), 5):
 mapping = {'G': p[0], 'O': p[1], 'T': p[2], 'U': p[3], 'N': p[4]}
 if is_solution(mapping):
 return mapping
 return None
 
