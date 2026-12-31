class Solution(object):
    def isLongPressedName(self, name, typed):
        
        i=0
        j=0

        while j<len(typed):
            if i<len(name) and name[i]==typed[j]:
                i+=1
                j+=1
            elif j>0 and typed[j]==typed[j-1]:
                j+=1
            else:
                return False
        return i ==len(name)

        
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna