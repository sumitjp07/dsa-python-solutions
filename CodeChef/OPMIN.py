"""
Problem Name: MIN To MAX (OPMIN)
Platform Link: https://www.codechef.com/practice/course/arrays-new/ARRAYSP01/problems/OPMIN
Approach:
    Find the minimum element m in the array, which becomes the target maximum.
    Count how many elements are strictly greater than m since each requires
    one replacement operation.
Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List


class Solution:
    def count_non_minimum(self, nums: List[int]) -> int:
        m = min(nums)
        return sum(1 for x in nums if x > m)


if __name__ == "__main__":
    sol = Solution()
    assert sol.count_non_minimum([1, 2]) == 1
    assert sol.count_non_minimum([2, 2, 3, 4]) == 2
    assert sol.count_non_minimum([1]) == 0
    print("All CodeChef OPMIN tests passed.")
