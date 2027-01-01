class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        lower_k, upper_k = 1, max(piles)

        while lower_k <= upper_k:
            mid_k = (lower_k + upper_k) // 2

            time = 0
            for pile in piles:
                time += (pile + mid_k - 1) // mid_k
            if time <= h:
                upper_k = mid_k - 1
            else:
                lower_k = mid_k + 1
        
        return lower_k