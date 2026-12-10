numbers = [4, 4, 2, 3, 2, 4]
count={}
for i in numbers:
    if i in count:
        count[i] += 1
    else:
        count[i] = 1
print(count)
# Q2: Count the frequency of every character.
word = "programming"
count={}
for i in word:
    if i in count:
        count[i] += 1
    else:
        count[i] = 1
print(count) 
# Q3 – Find the most frequent element
numbers = [4, 2, 4, 3, 2, 4, 2, 2]
count={}
most_frequent=0
answer = 0
for i in numbers:
    if i in count:
        count[i] += 1
    else:
        count[i] = 1
for i in count:
    if count[i] > most_frequent :
        most_frequent = count[i]
        answer = i
print(most_frequent)
print(answer)
# Next: Q4 – Find elements that appear only once.
numbers = [1, 2, 2, 3, 4, 4, 5, 6, 6]
count={}
num=[]
for i in numbers:
    if i in count:
        count[i] += 1
    else:
        count[i] = 1
for i in count:
    if count[i] == 1:
        num.append(i)
print(num)
# Q5 – Find duplicate elements
numbers = [1, 2, 3, 2, 4, 1, 5, 3]
count={}
duplicate=[]
for i in numbers:
    if i in count:
        count[i] += 1
    else:
        count[i] = 1
for i in count:
    if count[i] > 1:
        duplicate.append(i)
print(duplicate)
# Q6:First non-repeating character
word = "aabbcde"
count={}
for i in word:
    if i in count:
        count[i] += 1
    else:
        count[i] = 1
for i in count:
    if count[i] == 1:
        print(i)
        break
