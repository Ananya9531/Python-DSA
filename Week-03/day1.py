student = {
    "name": "Ananya",
    "age": 19,
    "course": "BCA"
}
# 1. Access values
print(student["name"])
# 2. Add a new key
student["city"]="mumbai"
print(student)
# 3. Update a value
student["age"] = 20
print(student)
# 4. Delete a key
del student["age"]
print(student)
# 5. Check whether a key exists
print("name" in student)
# 6. Loop through a dictionary
for key, value in student.items():
    print(key, value)


# frequencyuency Counting
arr = [4, 2, 4, 3, 2, 4, 5]

frequency = {}
for i in arr:
    if i in frequency:
        frequency[i] += 1
    else:
        frequency[i] = 1
print(frequency)
#Find the element with the highest frequencyuency
arr = [1, 3, 2, 3, 4, 1, 3, 2, 3]
frequency ={}
highest=0
highest_element=None
for i in arr:
    if i in frequency:
        frequency[i] += 1
    else:
        frequency[i] = 1
for i in frequency:
    if frequency[i] > highest:
        highest_element = i
        highest = frequency[i]
print(highest)
print(highest_element)
# First non-repeating element
arr = [4, 5, 1, 2, 1, 4, 5]
frequency={}
for i in arr:
    if i in frequency:
        frequency[i] += 1
    else:
        frequency[i] = 1
non_repeat = None
for i in frequency:
    if frequency[i] == 1:
        non_repeat = i
        break
print(non_repeat)
# Character frequencyuency in a String
text = "programming"
char_frequency={}
for i in text:
    if i in char_frequency:
        char_frequency[i] += 1
    else:
        char_frequency[i] = 1
print(char_frequency)

arr = [1, 2, 3, 2, 4, 1, 5, 3, 2]
frequency={}
highest=0
highest_ele=None
lowest=float('inf')
lowest_ele=None
for i in arr:
    if i in frequency:
        frequency[i] += 1
    else:
        frequency[i] = 1
# highest
for i in frequency:
    if frequency[i] > highest:
        highest = frequency[i]
        highest_ele = i
print(highest_ele)
# lowest
for i in frequency:
    if frequency[i] < lowest:
        lowest = frequency[i]
        lowest_ele = i
print(lowest_ele)
# appear exactly twice.
twice=[]
for i in frequency:
    if frequency[i] == 2:
        twice.append(i)
print(twice)