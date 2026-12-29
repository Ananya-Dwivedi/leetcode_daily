class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        window_sum=sum(arr[:k])
        count=0

        if window_sum>= threshold * k:
            count+=1
        for i in range (k,len(arr)):
            window_sum=window_sum-arr[i-k]+arr[i]
            if window_sum>= threshold* k:
                count+=1

        return count        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna