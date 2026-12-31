class Solution(object):
    def longestConsecutive(self, nums):
        num_set=set(nums)
        longest=0

        for num in num_set:
            if num-1 not in num_set:
                current=num
                length=1

                while current+1 in num_set:
                    current+=1
                    length+=1
                longest=max(longest,length)
        return longest
        
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna