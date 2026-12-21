# Move Zeroes
nums = [0, 1, 0, 3, 12]
new_array=[]
zero=0
for i in nums:
    if i == 0:
        zero += 1
    else:
        new_array.append(i)
new_array.extend([0]*zero)
print(new_array)

#Remove Element 
nums = [3, 2, 2, 3, 4, 2]
new_array=[]
val = 2
for i in nums:
    if i != val:
        new_array.append(i)
print(new_array)

#Remove Element (another approach)
nums = [3, 2, 2, 3, 4, 2]
val = 2
k=0
for i in range(len(nums)):
    if nums[i] != val:
        nums[k] = nums[i]
        k += 1
print(nums[:k])