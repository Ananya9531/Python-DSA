A =[1,2,3]
print(A)
# Append - Insert element at end of array -On average : O(1)
A.append(5)
print(A)
# Pop -Deleting element at the end of array - O(1)
A.pop()
print(A)
# Insert(not at the end of array) -O(n)
A.insert(2,6)
print(A)
# Modify an element - O(1)
A[0]=4
print(A)
# Accessing element given index i - O(1)
print(A[3])
# Checking if array has an element - o(n)
if 6 in A:
    print(True)
# checking length -o(1)
print(len(A))

# Strings

# Append to end of string - O(n)
s ="hello"
b=s+"z"
print(b)
# check if something is in string- o(n)
if "f" in s:
    print(True)
# Access positions - o(1)
print(s[2])
# checking length of string -O(1)
print(len(b))


# Day 3 Practice Questions

# 1.Print all elements of a list.

array=[1,6,9,8,3]
print(array)

# 2.Find the largest element.
largest = array[0]
for num in array:
    if num > largest:
        largest = num

print(largest)

# 3.Find the smallest element
smallest=array[0]

for numb in array :
    if numb < smallest:
        smallest = numb
print(smallest)

# 4.Calculate the sum of all elements.
print(sum(array))
    
# 5.Search for a particular element.
if 19 in array:
    print(True)
else:
    print(False)