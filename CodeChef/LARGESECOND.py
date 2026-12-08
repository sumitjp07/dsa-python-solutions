"""
Problem Name: Largest and Second Largest (LARGESECOND)
Platform Link: https://www.codechef.com/practice/course/arrays-new/ARRAYSP01/problems/LARGESECOND
Approach:
    Scan the array once while maintaining the largest distinct value (first)
    and the second-largest distinct value (second). Ignore duplicates of first
    when updating second, and return first + second.
Time Complexity: O(n)
Space Complexity: O(1)
"""

import sys
from typing import List


def max_two_distinct_sum(arr: List[int]) -> int:
    first = -1
    second = -1
    for val in arr:
        if val > first:
            second = first
            first = val
        elif first > val > second:
            second = val
    return first + second


def main() -> None:
    data = sys.stdin.read().strip().split()
    if not data:
        return
    t = int(data[0])
    idx = 1
    out = []
    for _ in range(t):
        n = int(data[idx])
        idx += 1
        arr = list(map(int, data[idx : idx + n]))
        idx += n
        out.append(str(max_two_distinct_sum(arr)))
    print("\n".join(out))


if __name__ == "__main__":
    assert max_two_distinct_sum([3, 7, 2, 1, 1, 5]) == 12
    assert max_two_distinct_sum([5, 9, 9, 8]) == 17
    assert max_two_distinct_sum([1, 2]) == 3
    print("All CodeChef LARGESECOND tests passed.")
