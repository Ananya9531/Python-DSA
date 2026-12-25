s = "racecar"
t = "carrace"
anagram=True
if len(s) == len(t):
    for char in s:
        count1 = 0
        count2 = 0
        for i in s:
            if i == char:
                count1 += 1
        for j in t:
            if j == char:
                count2 += 1
        if count1 != count2:
            anagram = False
else:
    anagram = False
if anagram:
    print("Valid Anagram")
else:
    print("Not Valid Anagram")

s = "racecar"
t = "carrace"
isAnagram = True
if len(s) != len(t):
    isAnagram = False
count={}
for char in s:
    count[char] = count.get(char,0)+1
for char in t:
    if char not in count or count[char] == 0:
        isAnagram = False
    count[char] -= 1
print(isAnagram)
