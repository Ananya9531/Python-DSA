Day 1 – Big O, Time Complexity & Space Complexity


A. What is Time Complexity?

Time complexity tells us how the number of operations performed by a program grows when the input size increases.

For example:
numbers = [10, 20, 30, 40, 50]
    print(numbers[0])

It accesses one element directly. Whether the list has 5 or 5,000 elements, it takes approximately the same number of operations.

That's O(1).


B. What is Space Complexity?

Space complexity tells us how much extra memory an algorithm needs as the input size increases.

Example:
numbers = [10, 20, 30, 40, 50]
    print(numbers[0])

The list is already given as input. If we only access an element without creating additional data structures, the auxiliary space is O(1).

But look at this:
new_list = []

for num in numbers:    
    new_list.append(num)

We create another list that grows with the input size.
Auxiliary space is O(n).

Important: Some explanations include the input memory in total space complexity. In interview questions, check whether they mean total space or auxiliary (extra) space.

    Big O notation – the important types

Notation	Meaning	Example

O(1)	   Constant	Access list element
O(log n)   Logarithmic	Binary search
O(n)	   Linear	One loop
O(n log n) Linearithmic	Merge sort
O(n²)	   Quadratic	Nested loops
O(2ⁿ)      Exponential	Some recursive solutions



       Understand these examples

O(1) – Constant time

def get_first(numbers):    
    return numbers[0]

Only one direct access, regardless of list size.



O(n) – Linear time

def print_numbers(numbers):    
    for num in numbers:       
        print(num)

If there are 10 elements, the loop runs 10 times. If there are 100, it runs 100 times.


O(n²) – Quadratic time

def print_pairs(numbers):   
    for i in numbers:       
        for j in numbers:            
            print(i, j)

For 5 elements, there are 25 pairs. For 10 elements, there are 100 pairs.


O(log n) – Logarithmic time

Binary search repeatedly divides a sorted search area into half. It doesn't check every element.


            Rules to remember
1. Ignore constants: O(2n) becomes O(n).
2. Ignore smaller terms: O(n² + n) becomes O(n²).
3. Consecutive loops: add their complexity, then keep the dominant term.
4. Nested loops: usually multiply their complexity.
5. Input size matters: one loop over n elements is O(n).