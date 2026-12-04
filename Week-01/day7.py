# Q1. Sum of all elements
numbers = [10, 20, 30, 40, 50]
total=0
for i in numbers:
    total += i
print(total)
# Q2. Count even and odd numbers
numbers = [12, 5, 8, 17, 20, 33, 40]
odd_count=0
even_count=0
for i in numbers:
    if i % 2 == 0:
        even_count += 1
    else:
        odd_count += 1
print("even count = ",even_count)
print("odd count = ",odd_count)
# Q3. Find the second largest element
numbers = [12, 45, 7, 89, 23, 56, 3]
largest = numbers[0]
second_largest = float('-inf')
for i in numbers:
    if i > largest:
        second_largest = largest
        largest = i
    elif i < largest and i > second_largest:
        second_largest = i
print(second_largest)
# Q4. Reverse an array
numbers = [10, 20, 30, 40, 50]
for i in range(len(numbers)-1,-1,-1):
    print(numbers[i])
# Q5. Search and count
numbers = [10, 20, 10, 30, 10, 40, 50]
target = 10
# Whether the target exists.
exists = False
for i in numbers:
    if i == target:
        exists = True
        break
print(exists)
# Its first index.
first_occurence=-1
for i in range(len(numbers)):
    if numbers[i] == target:
        first_occurence = i
        break
print(first_occurence)
# Total occurrences.
total_occurence = 0
for i in numbers:
    if i == target:
        total_occurence += 1
print(total_occurence)

# Q6. Remove duplicates
numbers = [10, 20, 10, 30, 20, 40]
new_list = []
for i in numbers:
    if i in new_list:
        continue
    else:
        new_list.append(i)
print(new_list)