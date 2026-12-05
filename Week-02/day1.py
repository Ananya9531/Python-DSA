# Strings

text = "Hello Python World"

# Q 1.Print the first and last character of a string.
print(text[0])
print(text[len(text)-1])

# Q 2.	Print every character using a loop.
for char in range(len(text)):
    print(text[char])

# Q 3.	Count the total number of characters without using len().
char_count=0
for char in text:
    char_count += 1
print(char_count)

# Q 4.Count how many vowels are present in a string.
vowel_count=0
for char in text:
    if char.lower() in "aeiou":
        vowel_count += 1
print(vowel_count)

# Q 5. Count the number of uppercase and lowercase letters.
upperCase_count = 0
lowerCase_count = 0
for char in text :
    if char.isupper():
        upperCase_count += 1
    elif char.islower():
        lowerCase_count += 1
print(upperCase_count)
print(lowerCase_count) 

# Q 6. Print the characters at even indices.
for char in range(len(text)):
    if char % 2 == 0:
        print(text[char])

# Q 7. Count how many consonants are present in "Hello Python World"
consonant_count = 0
for char in text:
    if char.isalpha() and char.lower() not in "aeiou":
        consonant_count += 1
print(consonant_count)
# Q 8.Print only the uppercase characters from "PyThOn PrOgRaMmInG".
text="PyThOn PrOgRaMmInG"
for char in text:
    if char.isupper():
        print(char)
# Q 9.Count how many spaces are present in "I love learning Python".
string = "I love learning Python"
space_count = 0
for i in string:
    if i == " ":
        space_count += 1
print(space_count)