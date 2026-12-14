"""
Problem Name: A Very Big Sum
Platform Link: https://www.hackerrank.com/challenges/a-very-big-sum/problem
Approach:
    Use Python's arbitrary-precision integers to avoid 32-bit overflow when
    summing large values up to 10^10 and return sum(ar) in a single pass.
Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List


def aVeryBigSum(ar: List[int]) -> int:
    return sum(ar)


if __name__ == "__main__":
    assert aVeryBigSum([1000000001, 1000000002, 1000000003, 1000000004, 1000000005]) == 5000000015
    assert aVeryBigSum([10000000000]) == 10000000000
    assert aVeryBigSum([1000000000, 2000000000, 3000000000]) == 6000000000
    print("All HackerRank A Very Big Sum tests passed.")
