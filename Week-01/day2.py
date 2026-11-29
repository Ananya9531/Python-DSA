# q no 1
n = 10
print(n)

# #Time complexity: o(1)
# Space complexity:o(1)
# why : Printing one variable takes constant time and space.

# q no 2
numbers = [1, 2, 3, 4, 5]

for num in numbers:
    print(num)

#Time complexity: o(n)
# Space complexity:o(1)
# why: Loop visits every element once.

# q no 3
numbers = [1, 2, 3, 4, 5]

print(numbers[3])

#Time complexity: o(1)
# Space complexity:o(1)
# why:it can access element by index directly.

# q no 4
n = 5

for i in range(n):
    print(i)

#Time complexity: o(n)
# Space complexity:o(1)
# why: loop runs n time

# q no 5
n = 5

for i in range(n):
    for j in range(n):
        print(i, j)

#Time complexity: o(n*n)
# Space complexity:o(1)
# why:nested loops each run n times.

# q no 6
n = 20

while n > 1:
    n //= 2

#Time complexity: o(log n)
# Space complexity:o(1)
# why: n is divided by 2 each time.

# q no 7
numbers = [1, 2, 3, 4, 5]
new_list = []

for num in numbers:
    new_list.append(num)

#Time complexity: o(n)
# Space complexity:o(n)
# why: Loop copies n elements into a new list.

# q no 8
n = 5

for i in range(n):
    for j in range(i):
        print(i, j)

#Time complexity: o(n*n)
# Space complexity:o(1)
# why:Inner loop runs 0,1,2... times and total grows quadratically.

# q no 9
n = 10

for i in range(n):
    print(i)

for j in range(n):
    print(j)

#Time complexity: o(n)
# Space complexity:o(1)
# why: Two separate loops.

# q no 10
numbers = [1, 2, 3, 4, 5]
total = 0

for num in numbers:
    total += num

print(total)

#Time complexity: o(n)
# Space complexity:o(1)
# why:Visits each element once,only one total variable is used.