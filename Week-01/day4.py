numbers=[10,20,53,64]

# Traversal
for num in numbers:
    print(num)
# time complexity:O(n)

# Insertion
numbers.append(25)
print(numbers)
# O(1)

# Deletion
numbers.remove(25)
print(numbers)
# O(n)

# Searching
target=53
for i in range(len(numbers)):
    if numbers[i] == target:
        print("found at index",i)
# O(n)

number = [10, 20, 30, 40, 50]

# 1.Print the elements in reverse order.
for i in range(len(number)-1,-1,-1):
    print(number[i])
# O(n)

# 2.Count how many elements are in the list.
print(len(number))
# O(1)

#3. Find the second-largest element.
largest = number[0]
sec_largest= float('-inf')
for i in number:
    if  i > largest :
        sec_largest=largest
        largest =i
    elif largest > i and i > sec_largest:
        sec_largest = i

print(sec_largest)
# O(n) time, O(1) extra space.