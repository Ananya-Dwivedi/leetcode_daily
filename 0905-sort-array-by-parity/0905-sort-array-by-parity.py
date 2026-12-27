class Solution:
    def sortArrayByParity(self, nums: list[int]) -> list[int]:
        left=0
        right=len(nums)-1
        while left<right :
            if nums[left]%2==0:
                left+=1
            else:
                nums[left],nums[right]=nums[right],nums[left]
                right-=1
        return nums
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna