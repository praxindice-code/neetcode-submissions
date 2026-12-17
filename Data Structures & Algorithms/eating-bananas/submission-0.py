class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        if h < len(piles):
            return False 


        ub = max(piles)
        lb = 1 

        ans = ub 
        while lb <= ub:
            guess = (ub + lb)//2 
            m = 0 
            for num in piles:
                m += -1 * ((-1 * num) // guess)
            if m > h:
                lb = guess + 1 
            else:
                ub = guess - 1 
                ans = min(ans, guess)
            
        return ans 
                


