# Two Sum – DSA Practice
# Question:

# Given an array of integers nums and an integer target, return the indices of the two numbers whose sum equals the target.

# Example 1:

# Input: nums = [2, 7, 11, 15]

# Target: 9

# Output: [0, 1]

# Example 2:

# Input: nums = [3, 2, 4]

# Target: 6

# Output: [1, 2]


# n = list(map(int, input().split()))
# target = int(input())

# for i in range(len(n)):
#     for j in range(i+1, len(n)):
#         if n[i] + n[j] == target:
#             print(i, j)

# optimal solution

# arr = list(map(int, input().split()))
# target = int(input())

# seen = set()

# for i in arr:
#     needed = target - i

#     if needed in seen:
#         print(needed, i)
#         break

#     seen.add(needed)

# else:
#     print("Not found")


# arr = [1,4,5,6,7,8]
# target = 13

# seen = {}

# for i, value in enumerate(arr):
#     needed = target - value

#     if needed in seen:
#         print(seen[needed], i)
#         break

#     seen[value] = i
# else:
#     print("Not Found")

# Input:
# nums = [10, 5, 25, 8, 15]

# Output:
# 25


# arr = list(map(int, input().split()))

# largest = arr[0]

# for i in range(len(arr)):
#     if arr[i] > largest:
#         largest = arr[i]

# print(largest)

# Input:
# arr = [10, 5, 25, 8, 15]

# Output:
# 15


# arr = [10, 5, 25, 8, 15]

# first_largest = None
# second_largest = None

# for i in arr:
#     if first_largest is None or i > first_largest:
#         second_largest = first_largest
#         first_largest = i

#     elif i != first_largest and second_largest is None or i > second_largest:
#         second_largest = i

# print(first_largest)
# print(second_largest)

# Input:
# arr = [1, 2, 2, 3, 1, 1, 4]

# Output:
# 1 appears 3 times
# 2 appears 2 times
# 3 appears 1 time
# 4 appears 1 time

# arr = [1, 2, 2, 3, 1, 1, 4]
# freq = {}

# for num in arr:
#     freq[num] = freq.get(num, 0)+1

# for k, v in freq.items():
#     print(f"{k} appears {v} times")


# Input:
# arr = [4, 5, 1, 2, 1, 4, 5]

# Output:
# 2

# arr = [1, 1, 2, 2, 3, 4, 4]
# freq = {}

# for i in arr:
#     freq[i] = freq.get(i, 0)+1

# for k, v in freq.items():
#     if v == 1:
#         print(k)
#         break


# Given an array and a target, return the indices of two numbers whose sum equals the target.

# arr = [2, 7, 11, 15]
# target = 9

# Output = [0, 1]

# arr = [2, 7, 11, 15]
# target = 9
# seen = {}

# for i, nums in enumerate(arr):
#     needed = target - nums

#     if needed in seen:
#         print([seen[needed], i])
#         break

#     seen[nums] = i

# Given an array, move all zeros to the end while maintaining the relative order of non-zero elements.

# Input:
# arr = [0, 1, 0, 3, 12]

# Output:
# [1, 3, 12, 0, 0]

# arr = [1,0,9,8,0,9,5]

# left = 0
# for right in range(len(arr)):
#     if arr[right] != 0:
#         arr[left], arr[right] = arr[right], arr[left]
#         left += 1

# print(arr)

# Given a sorted array, remove duplicates in-place and return the number of unique elements.

# Input:
# arr = [1, 1, 2, 2, 3, 4, 4]

# Output:
# 4

# Unique elements:
# [1, 2, 3, 4]