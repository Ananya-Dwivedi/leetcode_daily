
class Solution(object):
    def countGoodSubstrings(self, s):
        count=0

        for i in range(len(s)-2):
            window=s[i:i+3]
            if len(set(window))==3:
                count+=1

        return count        


        
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna