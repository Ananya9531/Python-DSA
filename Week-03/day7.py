# Product of Array Except Self – Revision
nums = [2, 3, 4]
answer=[]
for i in range(len(nums)):
    current=nums[i]
    mul = 1
    for j in range(len(nums)):
        if i != j :
            mul = mul * nums[j]
    answer.append(mul)
print(answer)  #time:o(n*n),space:o(n)
