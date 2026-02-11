from itertools import permutations
import random

def dna_seq(length): #generates a random DNA sequence of a given length
    return "".join(random.choices("ACGT", k=length))

def generate_dna_seq(sequence, length, step):  #generates a list of DNA sequences with a given length and step
    fragments = []
    for i in range(0, len(sequence) - length + 1, step):
        fragments.append(sequence[i:i + length])
    return fragments




#part of the code to find the shortest common superstring

def overlap(a, b):   #the function creates a score of the overlap between two DNA fragments
    score = 0
    min_len = min(len(a), len(b))
    for i in range(1, min_len+1):
        if a[-i:] == b[:i]:
            score = i
    return score

def merging(a, b):
    ov3rlp = overlap(a, b)     #ov3rlp stands for the variable that is tracking the overlap score of the overlap function
    return a + b[ov3rlp:]      #it is called ov3rlp to not confuse it with the overlap function
                               #the merging function merges the two DNA fragments returning the merged one


def greedy_algo(strings):      #implementation of the greedy algorithm
    strings = strings[:]
    while len(strings) > 1:
        max_overlap = -1
        best_i = -1
        best_j = -1
        merged = ""
        for i in range(len(strings)):
            for j in range(len(strings)):
                if i != j:
                    ov3rlp = overlap(strings[i], strings[j])
                    if ov3rlp > max_overlap:
                        max_overlap = ov3rlp
                        best_i = i
                        best_j = j
                        merged = merging(strings[i], strings[j])
        for i in sorted([best_i, best_j], reverse=True):
            strings.pop(i)
        strings.append(merged)
    return strings[0]    #returns the merged string
                    

def superstring(strings):   #this function takes a list of strings and returns the SCS
    s = strings[0]          #takes the first fragment of the list
    for i in range(1, len(strings)):   #iterates through the list and merges the overlapping fragments
        s = merging(s, strings[i])
    return len(s), s

def brute_algo(strings):
    min_len = float("inf")
    best_scs = None
    for perm in permutations(strings):
        current_len, current_scs = superstring(perm)
        if current_len < min_len:
            min_len = current_len
            best_scs = current_scs
    strings.clear()
    strings.append(best_scs)
    return best_scs


full_sequence = dna_seq(20)      
#print(full_sequence)

fragments = generate_dna_seq(full_sequence, 8, 2)
print(fragments)

result = greedy_algo(fragments.copy())
print("SCS performed by greedy algorithm:", result)

result2 = brute_algo(fragments.copy())
print("SCS performed by brute force algorithm:", result2)

#notes about the code: the brute force algorithm is not efficient for large sequences, it is very very slow 
#as it checks all the possible permutations of the fragments. For this reason the length of the DNA sequence is
#short and the fragments are also short
#To work with larger sequences and fragments a greedy algorithm is better as it provides not the optimal solution
#but a really good approximation of it.