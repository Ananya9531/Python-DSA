
# Today's topic-Maximum, Minimum & Sum

marks = [12, 45, 7, 89, 23, 56, 3]

# Question 1. Find the largest element.
largest=marks[0]
for i in marks:
    if i > largest:
        largest= i
print(largest)
# O(n)

# Question 2. Find the smallest element.
smallest=marks[0]
for i in marks:
    if i < smallest:
        smallest = i 
print(smallest)
# O(n)

# Question 3. Calculate the sum of all elements.
total=0
for i in marks:
      total += i
print(total)
# O(n)

# Question 4. Calculate the average of all elements.
total=0
for i in marks:
      total += i

average= total / len(marks) 
print(average)
# O(n)

# Question 5. Count how many numbers are even and how many are odd.
even_count=0
odd_count=0
for i in marks:
     if i % 2 == 0:
          even_count += 1
     else : 
         odd_count += 1
print(even_count)
print(odd_count)
# O(n)

# Question 6. Count positive and negative numbers
numbers = [12, -5, 0, 89, -23, 56, -3]
positive=0
negative=0
zero=0
for i in numbers:
     if i > 0:
          positive += 1
     elif i < 0:
          negative += 1
     else:
          zero += 1
print("Positive number count =",positive)
print("Negative number count =",negative)
print("Zero count =",zero)
# O(n)

# Question 7. Find how many times a target number appears
numbers = [10, 20, 30, 20, 40, 20, 50]
target=20
target_count = 0
for i in numbers:
     if i == target:
          target_count += 1
print("20 appears",target_count,"times")
# O(n)