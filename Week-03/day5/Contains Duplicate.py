# Contains Duplicate
nums = [1, 2, 3, 1]

if len(set(nums)) < len(nums):
    duplicate=True
else:
    duplicate =False
print(duplicate)