"""
Problem Name: Palindrome Split
Platform Link: https://www.hackerearth.com/community/problem/algorithm/palindrome-split-efe4c78a/
Approach:
    Every palindrome of length > 1 needs at least a matching pair of identical
    characters, and any pair forms a valid palindrome of length 2. Summing
    count(c) // 2 over all distinct characters yields the maximum count.
Time Complexity: O(n)
Space Complexity: O(1)
"""

from collections import Counter


def max_palindromic_subsequences(s: str) -> int:
    return sum(v // 2 for v in Counter(s).values())


if __name__ == "__main__":
    assert max_palindromic_subsequences("aaad") == 1
    assert max_palindromic_subsequences("fdffd") == 2
    assert max_palindromic_subsequences("abc") == 0
    print("All HackerEarth Palindrome Split tests passed.")
