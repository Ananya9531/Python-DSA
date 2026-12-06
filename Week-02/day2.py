# Q1. Search a character
word = "programming"
target = "g"
found = False
for i in word:
    if i == target :
        found = True
        break
print(found)
# Q2. Count a character
word = "mississippi"
target = "s"
char_count = 0
for i in word:
    if i == target:
        char_count += 1

print(char_count)
# Q3. Count vowels
word = "programming"
vowel_count = 0
for i in word:
    if i.lower() in "aeiou":
        vowel_count += 1
print(vowel_count)
# Q4. Count consonants
word = "programming"
consonent_count= 0
for i in word:
    if i.isalpha() and i.lower() not in  "aeiou":
        consonent_count += 1
print(consonent_count)
# Q5. Find the first occurrence
word = "development"
target = "v"
for i in range(len(word)):
    if word[i] == target:
        print(i)
        break
# Q6. Challenge – Count uppercase and lowercase
word = "PyThOn Programming"
upper_case_count = 0
lower_case_count = 0
for i in word:
    if i == " ":
        continue
    elif  i.islower():
        lower_case_count += 1
    elif i.isupper():
        upper_case_count += 1
print(upper_case_count)
print(lower_case_count)