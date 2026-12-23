class Solution(object):
    def isPerfectSquare(self, num):
        left=1
        right=num

        while left <= right :
            mid =(left + right ) //2
            sqr= mid * mid

            if sqr == num:
                return True
            elif sqr < num:
                left = mid+1
            else:
                right=mid-1
        return False
        
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna