class Solution:
    def maxArea(self, heights: List[int]) -> int:
        if not heights:
            return 0
        
        start, end = 0, len(heights) - 1
        best = 0
        while start < end:
            current = (end - start) * min(heights[start], heights[end])
            best = max(best, current)

            if heights[start] > heights[end]:
                end -= 1
            else:
                start += 1
        
        return best