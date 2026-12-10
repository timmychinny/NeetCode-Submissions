class Solution:
    def isPalindrome(self, s: str) -> bool:
        stripped = ""
        for char in s:
            if char.isalnum():
                stripped += char.lower()

        return stripped == stripped[::-1]
