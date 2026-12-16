# Problem 1: Two Sum

# brute-force approach
nums = [2, 7, 11, 15]
target = 9

for i in range(len(nums)):
    for j in range(i+1,len(nums)):
        if nums[i] + nums[j] == target:
            print(i,j)

# optimized dictionary
nums = [2, 7, 11, 15]
target = 9
seen={}

for i in range(len(nums)):
    current = nums[i]
    need = target - current
    if need in seen:
        print(seen[need],i)
    else:
        seen[current] = i
