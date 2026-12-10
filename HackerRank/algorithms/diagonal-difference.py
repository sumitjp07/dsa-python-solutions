"""
Problem Name: Diagonal Difference
Platform Link: https://www.hackerrank.com/challenges/diagonal-difference/problem
Approach:
    Iterate over each row i of the square matrix and accumulate row[i] - row[-1 - i]
    for the primary minus secondary diagonal difference. Return the absolute value.
Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List


def diagonalDifference(arr: List[List[int]]) -> int:
    return abs(sum(row[i] - row[-1 - i] for i, row in enumerate(arr)))


if __name__ == "__main__":
    assert diagonalDifference([[11, 2, 4], [4, 5, 6], [10, 8, -12]]) == 15
    assert diagonalDifference([[1, 2, 3], [4, 5, 6], [9, 8, 9]]) == 2
    assert diagonalDifference([[-7]]) == 0
    print("All HackerRank Diagonal Difference tests passed.")
