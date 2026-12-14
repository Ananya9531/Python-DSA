# Two-sum

# Approach 1: Brute Force - Nested Loops

arr = [2, 7, 11, 15]
target = 9
for i in range(len(arr)):
    for j in range(i+1,len(arr)):
        if arr[i] + arr[j] ==target:
            print(i,j)


# # Approach 2: Optimized - Dictionary (Hash Map)

arr = [2, 7, 11, 15]
target = 9
seen={}
for i in range(len(arr)):
    current = arr[i]
    needed = target - current
    if needed in seen:
        print(seen[needed],i)
    else:
        seen[current] = i
