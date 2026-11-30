class Solution:

    def countSubstrings(self, s: str) -> int:
        
        def center(l:int, r:int):
            ans = 0
            while l >=0 and r <= len(s) -1 and s[r] == s[l]:
                ans += 1 
                l -= 1 
                r += 1 
            return ans 

        anse = 0 
        for i in range(len(s)):
            anse += center(i, i)
            anse += center(i, i+1 )

        return anse