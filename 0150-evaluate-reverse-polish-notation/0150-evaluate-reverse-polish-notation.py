class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack=[]
        for token in tokens:
            if token not in ["+","-","*","/"]:
                stack.append(int(token))
            else:
                b=stack.pop()
                a=stack.pop()
                
                if token == "+":
                    stack.append(a+b)
                
                elif token == "-":
                    stack.append(a-b)
                
                elif token == "*":
                    stack.append(a*b)
                
                else:
                    stack.append(int(a/b))
        return stack[-1]
        
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna