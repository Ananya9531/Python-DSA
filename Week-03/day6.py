# Product of Array Except Self
nums = [1, 2, 3, 4]
answer =[]
for i in range(len(nums)):
    current=nums[i]
    mul = 1
    for j in range(len(nums)):
        if i != j: 
            mul = mul * nums[j]
    answer.append(mul)
print(answer)

#optimized solution
 
nums = [1, 2, 3, 4]
n=len(nums)
answer=[1]*n
prefix=1
for i in range(n):
    answer[i] = prefix
    prefix = prefix * nums[i]
suffix=1
for i in range(n -1,-1,-1):
    answer[i] = answer[i] * suffix
    suffix = suffix * nums[i]
print(answer)