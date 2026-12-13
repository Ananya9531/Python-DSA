# Q1. Find the element with the lowest frequency
arr = [4, 2, 4, 3, 2, 4, 5, 3]
frequency={}
lowest =float('inf')
lowest_ele=0
for i in arr:
    if i in frequency:
        frequency[i] += 1
    else:
        frequency[i] = 1
for i in frequency:
    if frequency[i] < lowest:
        lowest = frequency[i]
        lowest_ele = i
print(lowest_ele)
# Q2. Find all duplicate elements in an array
arr = [4, 2, 4, 3, 2, 4, 5, 3]
frequency={}
duplicate=[]
for i in arr:
    if i in frequency:
        frequency[i] += 1
    else:
        frequency[i] = 1
for i in frequency:
    if frequency[i]==1:
        continue
    elif i not in duplicate:
        duplicate.append(i)
print(duplicate)
# Q3. Find all elements that appear only once
arr = [4, 2, 4, 3, 2, 4, 5, 3]
frequency={}

for i in arr:
    if i in frequency:
        frequency[i] += 1
    else:
        frequency[i] = 1
for i in frequency:
    if frequency[i] == 1:
        print(i)
# Q4. Find the first non-repeating element
arr = [4, 2, 4, 3, 2, 4, 5, 3]
frequency={}

for i in arr:
    if i in frequency:
        frequency[i] += 1
    else:
        frequency[i] = 1
non_repeating=0
for i in frequency:
    if frequency[i] == 1:
        non_repeating = i
        break
print(non_repeating)
# Q5. Two Sum – find two numbers whose sum equals the target
arr = [4, 2, 4, 3, 2, 4, 5, 3]
target= 9
for i in range(len(arr)):
    for j in range(i+1,len(arr)):
        if arr[i] + arr[j] == target:
            print(arr[i],arr[j])
