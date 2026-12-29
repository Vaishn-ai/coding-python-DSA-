# Question : 1

# You have N positive integers. 
# Find the length of the longest continuous subarray with sum ≤ K.

# Input:

# N K
# a1 a2 ... aN

# Example:

# 5 7
# 2 1 3 4 1

# Output

# 3

# left = 0
# total = 0
# best = 0
# n, k = map(int, input().split())
# a = list(map(int, input().split()))

# for right in range(n):
#     total = total + a[right]

#     while total > k:
#         total = total - a[left]
#         left += 1

#     best = max(best, right-left+1)

# print(best)

# Why it is fast: left and right only move forward. So it takes O(n) time. This passes N = 10⁵.


# Question : 2

# You have a list of 0s and 1s. Find the longest continuous part with at most one 0.

# Input:
# 6
# 1 1 0 1 1 0

# Output:
# 5

# n = int(input())
# a = list(map(int, input().split()))

# left = 0
# best = 0
# zeros = 0

# for right in range(n):
#     if a[right] == 0:
#         zeros = zeros + 1

#     while zeros > 1:
#         if a[left] == 0:
#             zeros = zeros - 1
#         left += 1

#     best = max(best, right - left + 1)
# print(best)


# Question 3

# Find the longest continuous part with at most 2 zeros.

# Input:
# 8
# 1 0 1 0 1 0 1 1

# Output:
# 5

