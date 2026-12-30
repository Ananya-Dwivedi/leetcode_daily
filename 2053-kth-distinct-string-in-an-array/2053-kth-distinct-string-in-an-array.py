class Solution(object):
    def kthDistinct(self, arr, k):
        distinct_str={}
        for char in arr:
            distinct_str[char]=distinct_str.get(char,0)+1
        
        count=0
        for char in arr:
            if distinct_str[char]==1:
                count+=1
            
            if count==k:
                return char
            
        return ""

        
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna