class Solution(object):
    def maxProduct(self, nums):
        current_max=nums[0]
        current_min=nums[0]
        max_prod=nums[0]

        for i in range(1,len(nums)):
            
            num = nums[i]

            a = num
            b = current_max * num
            c = current_min * num

            current_max = max(a, b, c)
            current_min = min(a, b, c)

            max_prod = max(max_prod, current_max)


        return max_prod       

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna