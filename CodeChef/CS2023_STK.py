"""
Problem Name: CodeChef Streak (CS2023_STK)
Platform Link: https://www.codechef.com/practice/course/arrays-new/ARRAYSP01/problems/CS2023_STK
Approach:
    Track consecutive non-zero daily problem counts in a single pass for both Om
    and Addy to get each person's maximum streak, then compare the two maxima.
Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import Iterable


def max_streak(arr: Iterable[int]) -> int:
    best = 0
    curr = 0
    for x in arr:
        if x > 0:
            curr += 1
            if curr > best:
                best = curr
        else:
            curr = 0
    return best


def streak_winner(om_days: Iterable[int], addy_days: Iterable[int]) -> str:
    om = max_streak(om_days)
    addy = max_streak(addy_days)
    if om > addy:
        return "OM"
    if addy > om:
        return "ADDY"
    return "DRAW"


if __name__ == "__main__":
    assert streak_winner([1, 7, 3, 0, 2, 13], [0, 2, 3, 4, 5, 0]) == "ADDY"
    assert streak_winner([1, 3, 4], [3, 1, 2]) == "DRAW"
    assert streak_winner([1, 2, 3, 0, 1], [1, 2, 0, 2, 3]) == "OM"
    print("All CodeChef CS2023_STK tests passed.")
