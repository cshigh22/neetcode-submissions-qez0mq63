class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        left = 0
        hashset = set()

        for i in range(len(s)):
            while s[i] in hashset:
                hashset.remove(s[left])
                left += 1
            hashset.add(s[i])
            res = max(res, i - left + 1)
        return res