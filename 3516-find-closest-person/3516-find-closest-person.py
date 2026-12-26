class Solution:
    def findClosest(self, x: int, y: int, z: int) -> int:
        if abs(z-x)< abs(z-y):
            return 1
        elif abs(z-x) == abs(z-y):
            return 0
        else:
            return 2 
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna