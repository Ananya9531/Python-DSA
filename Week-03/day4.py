# contains duplicate 
nums = [1, 2, 3, 1]
duplicate=False
frquency={}
for i in nums:
    if i in frquency:
        frquency[i] += 1
    else:
        frquency[i] = 1
for i in frquency:
    if frquency[i] > 1 :
        duplicate = True
print(duplicate)
# another approach
nums = [1, 2, 3, 5]

if len(set(nums)) < len(nums):
    duplicate = True
else:
    duplicate = False
print(duplicate)

# Valid Anagram
s = "listen"
t = "silent"
valid_anagram=True
if len(s) == len(t):
    for char in s:
        count1 = 0
        count2= 0
        for  i in s:
            if char == i:
                count1 += 1
        for j in t:
            if char == j:
                count2 += 1
   
        if count1 != count2:
            valid_anagram=False 
else:
    valid_anagram = False
if valid_anagram :
    print("valid anagram")
else:
    print("Not valid anagram")

# another approach
s = "listen"
t = "silent"

valid_anagram=True
freq1 = {}
freq2 = {}
if len(s) == len(t):
    for i in s:
        if i in freq1:
            freq1[i] += 1
        else:
            freq1[i] = 1
    for j in t:
        if j in freq2:
            freq2[j] += 1
        else:
            freq2[j] = 1
    if freq1 != freq2:
        valid_anagram = False
else:
    valid_anagram= False
    
if valid_anagram :
    print("valid anagram")
else:
    print("Not valid anagram")
