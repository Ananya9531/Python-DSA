# Day 14 – Python DSA: Sets (Set Fundamentals)

# Q1. Remove duplicates
numbers = [1, 2, 2, 3, 4, 4, 5, 5, 6]
unique_num=set(numbers)
print(len(unique_num),unique_num)

# Q2. Find common elements
a = [1, 2, 3, 4, 5, 6]
b = [4, 5, 6, 7, 8, 9]
set1=set(a)
set2= set(b)
common_element=set1.intersection(set2)
print(common_element)

# Q3. Find unique elements from two lists
a = [1, 2, 3, 4, 5]
b = [4, 5, 6, 7, 8]
set1=set(a)
set2=set(b)
only_a=set1.difference(set2)
only_b=set2.difference(set1)
print(only_a)
print(only_b)

# Q4. Find elements that are NOT common
a = [1, 2, 3, 4, 5]
b = [4, 5, 6, 7, 8]
set1 = set(a)
set2 = set(b)
not_common = set1.symmetric_difference(set2)
print(not_common)

# Q5. Remove duplicates without using set()
numbers = [1, 2, 2, 3, 4, 4, 5, 1, 6]
unique=[]
for i in numbers:
    if i not in unique:
        unique.append(i)
print(unique)

# Q6:Find the total number of distinct elements across both lists.
a = [1, 2, 2, 3, 4, 5]
b = [2, 3, 3, 4, 6, 7]
n=[]
for i in a:
        if i not in n:
            n.append(i)
for j in b:
     if j not in n:
          n.append(j)
print(len(n))