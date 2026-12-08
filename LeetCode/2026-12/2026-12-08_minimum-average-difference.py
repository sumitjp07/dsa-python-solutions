"""
Problem Name: 2256. Minimum Average Difference
Platform Link: https://leetcode.com/problems/minimum-average-difference/
Approach:
    Precompute the total sum of the array and maintain a running prefix sum.
    At each index i, calculate the floor average of the first i + 1 elements
    and the remaining n - i - 1 elements (0 when i == n - 1), and return the
    smallest index that minimizes the absolute difference.
Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List


class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        total_sum = sum(nums)
        prefix_sum = 0
        min_diff = float("inf")
        best_index = 0

        for i, num in enumerate(nums):
            prefix_sum += num
            left_avg = prefix_sum // (i + 1)
            right_count = n - i - 1
            right_avg = (total_sum - prefix_sum) // right_count if right_count > 0 else 0
            diff = abs(left_avg - right_avg)

            if diff < min_diff:
                min_diff = diff
                best_index = i

        return best_index


if __name__ == "__main__":
    sol = Solution()
    assert sol.minimumAverageDifference([2, 5, 3, 9, 5, 3]) == 3
    assert sol.minimumAverageDifference([0]) == 0
    assert sol.minimumAverageDifference([4, 2, 0]) == 2
    print("All LeetCode Minimum Average Difference tests passed.")
