class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        a, result = 0, 0
        seen = set()

        for b in range(len(s)):
            while s[b] in seen:
                seen.remove(s[a])
                a += 1
            seen.add(s[b])
            result = max(result, b - a + 1)

        return result