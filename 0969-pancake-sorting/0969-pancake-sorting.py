class Solution(object):
    def pancakeSort(self, arr):
        flips = []
        n = len(arr)

        for size in range(n, 1, -1):

            max_index = arr.index(max(arr[:size]))

            if max_index == size - 1:
                continue

            if max_index != 0:
                arr[:max_index + 1] = arr[:max_index + 1][::-1]
                flips.append(max_index + 1)

            arr[:size] = arr[:size][::-1]
            flips.append(size)

        return flips
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna