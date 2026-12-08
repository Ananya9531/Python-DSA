# string practice

# Q1. Count vowels
word = "programming"
count_vowel = 0
for i in word:
    if i.lower() in "aeiou":
        count_vowel += 1
print(count_vowel)
# Q2. Reverse each word
sentence = "hello world python"
words= sentence.split()
new_sentence=""
for i in words:
    new_sentence += i[::-1]+" "
print(new_sentence)
# Q3. Check palindrome
word = "madam"
# word = "python" // output: Not Palindrome
palindrome=True
if word != word[::-1]:
    palindrome = False

if palindrome :
    print("palindrome")
else:
    print("Not palindrome")

# Q4. Find the first repeated character
word = "programming"
for i in word:
    count=0
    for g in word:
        if i == g:
            count += 1
    if count > 1:
        print(i)
        break
else:
    print("No repeated character")
# Q5. Count frequency of a character
word = "banana"
target = "a"
target_count = 0
for i in word:
    if i == target:
        target_count += 1
print(target_count)
# Q6. Remove duplicate characters
word = "programming"
new_word = ""
for i in word:
    if i not in new_word:
        new_word += i
print(new_word)
# Q7. Find the second most frequent character
word = "aabbcccddddd"

most_count = 0
second_count = 0

most_frequent = ""
second_most_frequent = ""

for i in word:
    count = 0

    for j in word:
        if i == j:
            count += 1

    if i == most_frequent or i == second_most_frequent:
        continue

    if count > most_count:
        second_count = most_count
        second_most_frequent = most_frequent

        most_count = count
        most_frequent = i

    elif count > second_count:
        second_count = count
        second_most_frequent = i

print(second_most_frequent)
# Q8. Find the longest word
sentence = "Python is very interesting"
word = sentence.split()
longest_word =""
for i in word:
    if len(i) > len(longest_word):
        longest_word = i
print(longest_word)
# Q9: Check anagrams
word1 = "listen"
word2 = "silent"
is_anagram= True
if len(word1) == len(word2):
    for char in word1:
        count1 = 0
        count2 = 0
        for i in word1:
            if i == char:
                count1 += 1
        for j in word2:
            if j == char:
                count2 += 1
        if count1 != count2 :
            is_anagram = False
else:
    is_anagram = False
if is_anagram:
    print("Anagram")
else:
 print("Not Anagram")
 