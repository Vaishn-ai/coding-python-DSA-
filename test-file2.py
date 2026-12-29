# Question 1 (Easy): Longest subarray

# You have N positive integers. Find the length of the longest continuous subarray with sum ≤ K.

# Input:
# N K
# a1 a2 ... aN

# Example:
# 5 7
# 2 1 3 4 1

# Output: 3 (because 2+1+3 = 6)

# Limits: N ≤ 10⁵, aᵢ ≤ 10⁴, K ≤ 10⁹

# Hint: O(N²) is too slow.


# n, k = map(int, input().split())
# a = list(map(int, input().split()))
# best = 0
# left = 0
# total = 0
# for right in range(n):
#     total = total + a[right]

#     while total > k:
#         total = total - a[left]

#         left += 1
#     best = max(best, right-left+1)
# print(best)

