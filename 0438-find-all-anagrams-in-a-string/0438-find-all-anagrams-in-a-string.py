from collections import Counter
class Solution(object):
    def findAnagrams(self, s, p):
        k=len(p)
        if k> len(s):
            return []

        p_count=Counter(p)
        window_count=Counter(s[:k])

        result=[]

        if p_count == window_count:
            result.append(0)

        for right in range(k,len(s)):
            left=right-k
       
            window_count[s[left]]-=1
            if  window_count[s[left]] ==0:
                del  window_count[s[left]]
            window_count[s[right]] += 1

            if window_count == p_count:
                result.append(left + 1)

        return result
            


        

        
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna