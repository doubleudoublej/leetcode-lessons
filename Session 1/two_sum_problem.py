# Leetcode Session 1 04092025
# Prepared for dEEEvelopers
# By WONG JIA JUN VP Ops

# Problem statement
# Problem 1:Two Sum Problem

'''
Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.

You may assume that each input would have exactly one solution, and you may not use the same element twice.

You can return the answer in any order.

Example 1:

Input: nums = [2,7,11,15], target = 9
Output: [0,1]
Explanation: Because nums[0] + nums[1] == 9, we return [0, 1].
Example 2:

Input: nums = [3,2,4], target = 6
Output: [1,2]
Example 3:

Input: nums = [3,3], target = 6
Output: [0,1]
 

Constraints:

2 <= nums.length <= 104
-109 <= nums[i] <= 109
-109 <= target <= 109
Only one valid answer exists.
 

Follow-up: Can you come up with an algorithm that is less than O(n2) time complexity?
'''


# Approach

# Method 1: Simple but crude
def two_sum_bruteforce(nums, target):
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            if nums[i] + nums[j] == target:
                return [i,j]
            
'''
This method checks through basically every possible pair of numbers in the list to see whether they can add up to the target.

It is a nested loop. so the outer loop (i) and inner loop (j)

Using example of [3,2,4], target = 6

The outer loop (i) picks the first number which is 3,
the inner loop (j) then picks the next number which is 2, and checks if 3 + 2 == 6.
If not, it moves to the next number which is 4, and checks if 3 + 4 == 6.
If a match is found, it returns the indices.

However, since 3+2 and 3+4 are not equal to 6, 
outer loop (i) then moves over to the next number which is 4.
inner loop (j) then repeats the same step and check whether have any number that make up the sum 6.

This method not very efficient if the list is super long.


'''


            
# Method 2: Using a Hash Map // Dictionary
def two_sum_hashmap(nums, target):
    seen = {}
    for i, num in enumerate(nums): # indexing the elements
        need = target - num
        if need in seen:
            return [seen[need], i]
        seen[num] = i  

'''
For the given example of nums = [3, 2, 4] and target = 6

Breaking it down, this is what is going on with "seen":

-- BTW enumerating just makes the numbers inside the list have indexing so easier to reference, 
aka 3 --> 0, 2 --> 1, 4 --> 2; allowing you to loop through both index and value at the same time.

for i = 0, num = 3
    need = 6 - 3 = 3 [target - num]
    seen = {3: 0} # adding 3 with its index 0

for i = 1, num = 2
    need = 6 - 2 = 4
    seen = {3: 0, 2: 1}

for i = 2, num = 4
    need = 6 - 4 = 2
    2 is in seen, so we return [seen[need], i] --> return [seen[2], 2] --> [1, 2]

'''
