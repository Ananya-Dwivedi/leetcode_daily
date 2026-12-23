import math
class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        left=0
        right =math.isqrt(c)

        while left <=right:
            
            res=left*left + right *right 
            if res == c:
                return True 
            elif res< c:
                left = left+1
            else:
                right =right-1
        return False
        
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna