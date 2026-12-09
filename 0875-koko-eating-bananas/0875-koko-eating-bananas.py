import math 
class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
    
        def helper(k):
            counter = 0
            for pile in piles:
                counter += math.ceil(pile / k)
            return counter
        
        left = 1
        right = max(piles)
        middle = (right + left) // 2
        while left < right:
            middle = (right + left) // 2
            if helper(middle) <= h:
                right = middle
            elif helper(middle) >= h:
                left = middle + 1
        return left
            

    

        
        