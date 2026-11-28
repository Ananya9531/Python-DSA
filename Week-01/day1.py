# q no 1
numbers = [2, 4, 6, 8, 10]

print(numbers[2]) 
#Time complexity: o(1)
# Space complexity:o(1)
# why: it access element directly

# q no 2

numbers = [1, 2, 3, 4, 5]

for num in numbers:
    print(num) 

#Time complexity: o(n)
# Space complexity:o(1)
# why:we have to use loops here

# q no 3

numbers = [1, 2, 3, 4]

for i in numbers:
    for j in numbers:
        print(i, j)   

#Time complexity: o(n*n)
# Space complexity:o(1)
# why: nested loops

# q no 4

n = 16

while n > 1:
    n = n // 2 

#Time complexity: o(log n)
# Space complexity:o(1)
# why: we are dividing n by 2 each times

# q no 5

numbers = [1, 2, 3, 4, 5]

new_list = []

for num in numbers:
    new_list.append(num * 2)

#Time complexity: o(n)
# Space complexity:o(n)
# why: we use one  new list here