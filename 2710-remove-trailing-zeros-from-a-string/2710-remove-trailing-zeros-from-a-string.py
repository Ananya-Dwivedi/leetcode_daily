class Solution:
    def removeTrailingZeros(self, num: str) -> str:
        while(num.endswith('0'))  :
            num=num[:len(num)-1]

        return num

        


        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna