from collections import Counter
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t:
            return ""

        need=Counter(t)
        window={}
        have=0  # checks how many dintinct characters do we have rn for our current window 
        required=len(need) # how many is required for the s like to compare it with the have .

        start=0  # conatins index of the stat of the min len substr 
        min_len=float("inf")
        left=0

        for right in range(len(s)):
            char=s[right]
            window[char]=window.get(char,0)+1

            if char in need and window[char]==need[char]:
                have+=1
            
              #Because "AAABBC" is valid, but maybe we can remove some unnecessary characters and still have A, B, and C.
            while have ==required :
                if right -left+1 <min_len:
                    min_len= right -left+1
                    start=left

                left_char = s[left]
                window[left_char] -= 1

                if left_char in need and window[left_char] < need[left_char]:
                    have -= 1

                left += 1

        if min_len == float("inf"):
            return ""

        return s[start:start + min_len]
                




        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna