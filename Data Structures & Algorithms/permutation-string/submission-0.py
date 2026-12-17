class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
            
        seen1 = [0] * 26
        seen2 = [0] * 26
        
        for s in s1:
            seen1[ord(s) - ord("a")] += 1
            
        l = 0
        for r in range(len(s2)):
            seen2[ord(s2[r]) - ord("a")] += 1
            
            if r - l + 1 > len(s1):
                seen2[ord(s2[l]) - ord("a")] -= 1
                l += 1
                
            if seen1 == seen2:
                return True
                
        return False
