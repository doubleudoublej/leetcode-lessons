# Leetcode Session 1 04092025
# Prepared for dEEEvelopers
# By WONG JIA JUN VP Ops

# Problem statement
# Problem 121: Best Time to Buy and Sell Stock

'''
You are given an array prices where prices[i] is the price of a given stock on the ith day.

You want to maximize your profit by choosing a single day to buy one stock and choosing a different day in the future to sell that stock.

Return the maximum profit you can achieve from this transaction. If you cannot achieve any profit, return 0.

 

Example 1:

Input: prices = [7,1,5,3,6,4]
Output: 5
Explanation: Buy on day 2 (price = 1) and sell on day 5 (price = 6), profit = 6-1 = 5.
Note that buying on day 2 and selling on day 1 is not allowed because you must buy before you sell.
Example 2:

Input: prices = [7,6,4,3,1]
Output: 0
Explanation: In this case, no transactions are done and the max profit = 0.
'''


# Method 1: Brute Force
def max_profit_bruteforce(prices):
    max_profit = 0
    for i in range(len(prices)):
        for j in range(i+1, len(prices)):
            profit = prices[j] - prices[i]
            if profit > max_profit:
                max_profit = profit
    return max_profit

'''
Same logic as the two sum problem.

Checking for every single pair in the list.
Take for example example 1: prices = [7,1,5,3,6,4]

outer loop i handles buying, inner loop handles selling

outer loop i buy at 7, inner loop j checks selling at 1, 5, 3, 6, 4
for all is losing money, so is negative which is less than 0, hence max_profit remains 0.

outer loop i then moves to next which is 1, inner loop j then checks selling at the remaining 5,3,6,4
then for this it,
first is 5-1 = 4, then updates max profit to 4.
then 3-1 = 2, no update since 2<4.
then 6-1 = 5, then updates max profit to 5.
then 4-1 = 3, no update since 3<5.

then continue down the line for the remaining numbers inside the list to get max profit = 5.
'''

# Method 2: One Pass
def max_profit_one_pass(prices):
    max_profit = 0
    min_price = float('inf')
    for price in prices:
        if price < min_price:
            min_price = price
        elif price - min_price > max_profit:
            max_profit = price - min_price
    return max_profit

'''
This function basically keeps track of the lowest price seen so far aka min_price.
For those who learnt DSA, this is a greedy algo.

For the example of prices = [7,1,5,3,6,4]

It starts off looking at price = 7,
since 7 < inf, updates min price to 7
looks at 1, min price = 1
looks at 5, since 5 is NOT smaller than 1, goes to the elif condition which is
5 - 1 = 4 > 0, hence updates max profit to 4
looks at 3, since 3 is not smaller than 1, goes elif,
3-1 = 2 which is NOT larger than current max profit = 4, hence stays at 4

... continue down the list to get max profit = 6 - 1 = 5

Consider that this just looks for the lowest low and the highest high and get the difference.
Finding the valley and the peaks of the "mountain" in this case is the stock market.

Can also think of it like
"Imagine i bought it this day (lowest point) and sold it at this day (highest point)"


'''

