class Solution(object):
    def divide(self, dividend, divisor):
        # Mathematical approach
        # a=abs(dividend)
        # b=abs(divisor)
        # count=0
        # while a>=b:
        #     a=a-b
        #     count+=1

        
        # if (divisor<0) != (dividend<0):
        #     count=-count

        # return count   


        # Bits Manipulation approach --> the optimal one 
        
        INT_MAX = 2**31 - 1
        INT_MIN = -(2**31)

        if dividend == INT_MIN and divisor == -1:
            return INT_MAX

        negative = (dividend < 0) != (divisor < 0)

        a = abs(dividend)
        b = abs(divisor)

        result = 0

        while a >= b:

            temp = b
            multiple = 1

            while a >= (temp << 1):
                temp <<= 1
                multiple <<= 1

            a -= temp
            result += multiple

        if negative:
            result = -result

        return result


        
             
        
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna