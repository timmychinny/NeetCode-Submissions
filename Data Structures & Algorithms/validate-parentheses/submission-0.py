class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        brackets = {
            ")": "(",
            "}": "{",
            "]": "["
        }

        for ch in s:
            if ch in brackets:
                if not stack:
                    return False
                pair = stack.pop()
                if pair != brackets[ch]:
                    return False
            else:
                stack.append(ch)
        
        return not stack
        