class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        ans, l, r = 1+k, 0, 0
        seen = {} 


        while r < len(s):

            if s[r] not in seen:
                seen[s[r]] = 1 
                r += 1 
                val = max(seen.values())
                diff = r - l - val


                
                if diff <= k:
                    ans = max(r-l, ans)
                else:
                    while diff > k and l <= r:
                        seen[s[l]] -= 1
                        val = max(seen.values()) 
                        

                        l += 1
                        diff = r - l - val





            else: 
                seen[s[r]] += 1

                r += 1 
                val = max(seen.values())
                diff = r - l - val


                if diff <= k:
                    ans = max(r-l, ans)
                else:
                    while diff > k and l <= r:
                        seen[s[l]] -= 1
                        val = max(seen.values()) 
                        

                        l += 1
                        diff = r - l - val
        return ans 
                 

