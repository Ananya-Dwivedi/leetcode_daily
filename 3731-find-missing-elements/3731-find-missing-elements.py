class Solution(object):
    def findMissingElements(self, nums):
        seen=set(nums)
        result=[]

        smallest=min(nums)
        largest=max(nums)

        for num in range(smallest+1,largest):
            if num not in seen:
                result.append(num)

        return result 

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna