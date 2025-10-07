# Find the first non-repeating character in a string
# Input: "aabbcddee" â†’ Output: "c"

s = "aabbcddee"
for char in s:
    if s.count(char) == 1:  
        print(char)
        # break

# Write a program to print a hollow square pattern using loops.

n = 5  
for i in range(n):
    for j in range(n):
        if i == 0 or i == n-1 or j == 0 or j == n-1:
            print("*", end="")
        else:
            print(" ", end="")
    print()


# Check if two strings are anagrams
# Input: "listen", "silent" â†’ Output: True

str1 = "listen"
str2 = "silent"
if sorted(str1) == sorted(str2):
    print("Its anagram")
else:
    print("Its not anagram")

# Reverse the order of words in a sentence
# Input: "I love React" â†’ Output: "React love I"

sentence = "I love React"
words = sentence.split() 
reversed_words = words[::-1]  
reversed_sentence = " ".join(reversed_words)
print(reversed_sentence)


# Find the longest word in a string
# Input: "Learning Python is fun" â†’ Output: "Learning"

sentence = "Learning Python is fun"
words = sentence.split()
longest_word = ""
for word in words:
    if len(word) > len(longest_word):
        longest_word = word
print(longest_word)


