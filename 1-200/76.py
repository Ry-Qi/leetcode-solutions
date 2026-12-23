# No. 76
# Given two strings s and t of lengths m and n respectively,
# return the minimum window substring of s such that
# every character in t (including duplicates) is included in the window.
# If there is no such substring, return the empty string "".

# The testcases will be generated such that the answer is unique.

# Example 1:

# Input: s = "ADOBECODEBANC", t = "ABC"
# Output: "BANC"
# Explanation: The minimum window substring "BANC" includes 'A', 'B', and 'C' from string t.
# Example 2:

# Input: s = "a", t = "a"
# Output: "a"
# Explanation: The entire string s is the minimum window.

from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        tCnt = Counter(t)
        vCnt = 0
        win = defaultdict(int)
        i, j = 0, 0
        res = ''
        while j < len(s):
            win[s[j]] += 1
            if win[s[j]]==tCnt[s[j]]:
                vCnt+=1
            while vCnt==tCnt:
                res = s[i:j+1] if res=='' or len(res)>j-i+1 else res
                win[s[i]]-=1
                if win[s[i]]+1 == tCnt[s[i]]:
                    vCnt-=1
                i+=1
            j+=1
        return res





print(Solution().minWindow("ADOBECODEBANC", "ABC"))
