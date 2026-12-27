class Solution:
    def validPalindrome(self, s: str) -> bool:
        def isPalindrome(left, right):

            while left < right:

                if s[left] != s[right]:
                    return False

                left += 1
                right -= 1

            return True

        left = 0
        right = len(s) - 1

        while left < right:

            if s[left] != s[right]:

                return (
                    isPalindrome(left + 1, right)
                    or
                    isPalindrome(left, right - 1)
                )

            left += 1
            right -= 1

        return True
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna