class Solution:
    def findPeaks(self, mountain: List[int]) -> List[int]:
        res=[]

        for i in range(1,len(mountain)-1):
            if mountain[i]> mountain[i-1] and mountain[i]> mountain[i+1]:
                res.append(i)
            

        return res
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna