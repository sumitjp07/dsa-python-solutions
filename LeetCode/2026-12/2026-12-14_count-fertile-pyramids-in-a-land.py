"""
Problem Name: 2088. Count Fertile Pyramids in a Land
Platform Link: https://leetcode.com/problems/count-fertile-pyramids-in-a-land/
Approach:
    Use 1D rolling DP bottom-up for upright pyramids and top-down for inverse
    pyramids. Each fertile cell with max apex height h contributes h - 1 valid
    pyramids of height >= 2.
Time Complexity: O(m * n)
Space Complexity: O(n)
"""

from typing import List


class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def count(row_indices) -> int:
            it = iter(row_indices)
            dp = grid[next(it)][:]
            ans = 0
            for r in it:
                cur = grid[r][:]
                for c in range(1, n - 1):
                    if cur[c]:
                        cur[c] = 1 + min(dp[c - 1], dp[c], dp[c + 1])
                        ans += cur[c] - 1
                dp = cur
            return ans

        return count(range(m - 1, -1, -1)) + count(range(m))


if __name__ == "__main__":
    sol = Solution()
    assert sol.countPyramids([[0, 1, 1, 0], [1, 1, 1, 1]]) == 2
    assert sol.countPyramids([[1, 1, 1], [1, 1, 1]]) == 2
    assert sol.countPyramids([[1, 1, 1, 1, 0], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [0, 1, 0, 0, 1]]) == 13
    print("All LeetCode Count Fertile Pyramids tests passed.")
