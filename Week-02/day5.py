# Array & String questions
# Q1. Move all zeros to the end
numbers = [0, 1, 0, 3, 12]
new_array=[]
zero=0
for i in numbers:
    if i == 0:
        zero += 1
    else:
        new_array.append(i)
new_array.extend([0]*zero)
print(new_array) #o(n)

# Q2. Find the missing number
numbers = [1, 2, 4, 5, 6]

total = 6 * (6 + 1) // 2
num_sum= sum(numbers)

missing_num= total - num_sum

print(missing_num) #o(n)

# Q3: Find common elements in two lists.
list1 = [10, 20, 30, 40]
list2 = [20, 40, 50, 60]

match_list=[]
for i in list1:
    for j in list2:
        if i == j and i not in match_list  :
            match_list.append(i)
print(match_list)#o(n*n)

# Q4. Reverse a string without slicing
word = "programming"
reversed_word= ""
for i in range(len(word)-1,-1,-1):
    reversed_word += word[i]

print(reversed_word)#o(n*n)

# Q5. Check palindrome
word = "madam"
is_palindrome=True
if word != word[::-1]:
    is_palindrome = False

if is_palindrome:
    print("palindrome")
else:
    print("not palindrome")#o(n)
# Q6. Find the first non-repeating character
word = "swiss"
for i in word:
    count = 0
    for s in word:
        if i == s:
            count += 1
    if count == 1:
        print(i)
        break
#o(n*n)