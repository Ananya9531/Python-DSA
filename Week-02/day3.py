# Q1. First non-repeating character
word = "aabbcdd"
char= "d"
for i in word:
    count = 0
    for d in word :
        if i == d:
            count +=1
    if count == 1:
        print(i)
        break
# Q2. Find duplicate characters
word = "programming"
new_string=""
for i in word:
    count = 0
    for n in word:
        if i == n:
            count += 1
    if count > 1 and i not in new_string:
        print(i)
    new_string += i
# Q3. Check whether two strings are anagrams.
word1 = "listen"
word2 = "silent"
is_anagram = True
if len(word1) == len(word2):
    for char in word1:
        count1 = 0
        count2 = 0
        for i in word1:
            if char == i:
                count1 += 1
        for j in word2:
            if char == j:
                count2 += 1
        if count1 != count2:
            is_anagram = False
            break
else:
    is_anagram = False
if is_anagram:
    print("Anagram")
else:
    print("Not Anagram")