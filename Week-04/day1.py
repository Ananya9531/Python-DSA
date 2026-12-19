nums = [1, 2, 3, 4, 5]
nums.pop()
mul = 1
for i in range(len(nums)):
    current = nums[i]
    mul = mul * nums[i]

print(mul)
    
nums = [12, 35, 1, 10, 34, 1]
largest = nums[0]
sec_largest = float('-inf')
for i in nums:
    if  i > largest:
        sec_largest = largest
        largest= i
    elif largest > i and i > sec_largest:
        sec_largest = i
print(sec_largest)