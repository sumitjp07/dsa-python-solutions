"""
Problem Name: Simple Array Sum
Platform Link: https://www.hackerrank.com/challenges/simple-array-sum/problem
Approach:
    Traverse the array of integers once and accumulate the sum of all elements
    using Python's built-in linear summation.
Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List


def simpleArraySum(ar: List[int]) -> int:
    return sum(ar)


if __name__ == "__main__":
    assert simpleArraySum([1, 2, 3, 4, 10, 11]) == 31
    assert simpleArraySum([1, 2, 3]) == 6
    assert simpleArraySum([0]) == 0
    print("All HackerRank Simple Array Sum tests passed.")
