# Problem:

# Given an integer array nums, return True if any value appears at least twice in the array.
# Return False if every element is distinct.

# Input: nums = [1, 2, 3, 1]
# Output: True

# Input: nums = [1, 2, 3, 4]
# Output: False

# Input: nums = [1, 1, 1, 3, 3, 4]
# Output: True

# class Solution:
#     def containsDuplicate(self, nums: List[int]) -> bool:

#         freq = {}

#         for i in nums:
#             freq[i] = freq.get(i, 0)+1

#         for k,v in freq.items():
#             if v > 1:
#                 return True

#         else:
#             return False


# Optimal solution

# class Solution:
#     def containsDuplicate(self, nums: List[int]) -> bool:

#         seen = set()

#         for i in nums:
#             if i in seen:
#                 return True

#             seen.add(i)

#         return False


# Question 2 – Valid Anagram

# s = "anagram"
# t = "nagaram"

# Output: True

# s = "rat"
# t = "car"

# Output: False

# class Solution:
#     def isAnagram(self, s: str, t: str) -> bool:

#         freq1 = {}
#         freq2 = {}

#         for i in s:
#             freq1[i] = freq1.get(i, 0)+1

#         for j in t:
#             freq2[j] = freq2.get(j, 0)+1

#         return freq2 == freq1

# Two Sum
# This is one of the most important interview questions.

# Problem: Given an array of integers nums and an integer target, return the indices of the two numbers that add up to the target.

# nums = [2, 7, 11, 15]
# target = 9

# Output: [0, 1]

