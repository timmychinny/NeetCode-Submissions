class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left, counts = 0, {}
        max_frq = 0
        best = 0

        for right, char in enumerate(s):
            counts[char] = counts.get(char, 0) + 1
            max_frq = max(max_frq, counts[char])
            while (right - left + 1) - max_frq > k:
                counts[s[left]] -= 1
                left += 1
            best = max(best, right - left + 1)
        
        return best

        