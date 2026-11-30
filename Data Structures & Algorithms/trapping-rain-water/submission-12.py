class Solution:
    def trap(self, height: List[int]) -> int:
        l, r = 0, len(height) - 1
        ans = 0 

        while l < r :

            mini = min(height[l], height[r])

            if height[l] <= height[r] :
                while height[l] <= height[r] and  l < r :
                    l += 1 
                    if height[l] > mini:
                        mini = height[l]
                    ans += mini - height[l]



            elif height[r] < height[l] :
                while height[l] > height[r] and  l < r :
                    r -= 1 
                    if height[r] > mini:
                        mini = height[r]
                    ans += mini - height[r]

            
            



        return ans 

