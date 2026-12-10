"""
Problem Name: 2301. Match Substring After Replacement
Platform Link: https://leetcode.com/problems/match-substring-after-replacement/
Approach:
    Precompute bitmasks of character positions in s, then merge each character
    in sub with all characters it can map to into match_mask[ch]. Intersect
    valid start indices across all offsets of sub and stop early if empty.
Time Complexity: O(K + (N + M) * ceil(N / w))
Space Complexity: O(Sigma * ceil(N / w) + K)
"""

from typing import List


class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        n, m = len(s), len(sub)
        pos_mask = {}
        for i, ch in enumerate(s):
            pos_mask[ch] = pos_mask.get(ch, 0) | (1 << i)

        allowed = {}
        for old, new in mappings:
            if old in allowed:
                allowed[old].add(new)
            else:
                allowed[old] = {new}

        match_mask = {}
        for ch in set(sub):
            mask = pos_mask.get(ch, 0)
            for nxt in allowed.get(ch, ()):
                mask |= pos_mask.get(nxt, 0)
            match_mask[ch] = mask

        valid = (1 << (n - m + 1)) - 1
        for j, ch in enumerate(sub):
            valid &= match_mask[ch] >> j
            if not valid:
                return False
        return True


if __name__ == "__main__":
    sol = Solution()
    assert sol.matchReplacement("fool3e7bar", "leet", [["e", "3"], ["t", "7"], ["t", "8"]]) is True
    assert sol.matchReplacement("fooleetbar", "f00l", [["o", "0"]]) is False
    assert sol.matchReplacement("Fool33tbaR", "leetd", [["e", "3"], ["t", "7"], ["t", "8"], ["d", "b"], ["p", "b"]]) is True
    print("All LeetCode Match Substring After Replacement tests passed.")
