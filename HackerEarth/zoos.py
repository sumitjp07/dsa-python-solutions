"""
Problem Name: Zoos
Platform Link: https://www.hackerearth.com/practice/basic-programming/input-output/basics-of-input-output/practice-problems/algorithm/is-zoo-f6f309e7/
Approach:
    Count the number of 'z' and 'o' characters in the input word and check
    whether the count of 'o' is exactly twice the count of 'z'.
Time Complexity: O(n)
Space Complexity: O(1)
"""

import sys


def is_similar_to_zoo(word: str) -> str:
    z_count = word.count("z")
    o_count = word.count("o")
    return "Yes" if 2 * z_count == o_count else "No"


def main() -> None:
    word = sys.stdin.readline().strip()
    if word:
        print(is_similar_to_zoo(word))


if __name__ == "__main__":
    assert is_similar_to_zoo("zzzoooooo") == "Yes"
    assert is_similar_to_zoo("zzoooo") == "Yes"
    assert is_similar_to_zoo("zzooo") == "No"
    print("All HackerEarth Zoos tests passed.")
