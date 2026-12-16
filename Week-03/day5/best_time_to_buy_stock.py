prices = [7, 1, 5, 3, 6, 4]
prices = [2, 4, 1]
min_price=float('inf')
max_profit = 0

for i in prices:
    if i < min_price:
        min_price = i
    profit = i - min_price
    if profit > max_profit:
        max_profit = profit
print(max_profit) #Time: O(n) , Space: O(1)
