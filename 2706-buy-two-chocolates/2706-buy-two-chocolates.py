class Solution(object):
    def buyChoco(self, prices, money):
        prices.sort()

        products = 0
        money_in_use = money

        for i in range(len(prices)):

            if products == 2:
                break

            if prices[i] <= money_in_use:
                products += 1
                money_in_use -= prices[i]

        if products < 2:
            return money

        return money_in_use

        
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna