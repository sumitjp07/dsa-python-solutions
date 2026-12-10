"""
Problem Name: Favourite Singer
Platform Link: https://www.hackerearth.com/practice/basic-programming/input-output/basics-of-input-output/practice-problems/algorithm/favourite-singer-a18e086a/
Approach:
    Count song frequencies for each singer ID using collections.Counter.
    Find the maximum song count and return how many singers match that maximum.
Time Complexity: O(n)
Space Complexity: O(n)
"""

import sys
from collections import Counter
from typing import List


def count_favourite_singers(singers: List[int]) -> int:
    counts = Counter(singers)
    max_freq = max(counts.values())
    return sum(1 for c in counts.values() if c == max_freq)


def main() -> None:
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    singers = list(map(int, data[1 : n + 1]))
    print(count_favourite_singers(singers))


if __name__ == "__main__":
    assert count_favourite_singers([1, 1, 2, 2, 4]) == 2
    assert count_favourite_singers([7, 7, 7, 3]) == 1
    assert count_favourite_singers([1000000000000000, 500000000000000, 1]) == 3
    print("All HackerEarth Favourite Singer tests passed.")
