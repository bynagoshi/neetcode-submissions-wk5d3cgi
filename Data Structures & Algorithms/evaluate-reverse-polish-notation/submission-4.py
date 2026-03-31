class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for x in tokens:
            if x == "+":
                second = stack.pop()
                first = stack.pop()
                stack.append(int(first) + int(second))
            elif x == "-":
                second = stack.pop()
                first = stack.pop()
                stack.append(int(first) - int(second))
            elif x == "*":
                second = stack.pop()
                first = stack.pop()
                stack.append(int(first) * int(second))
            elif x == "/":
                second = stack.pop()
                first = stack.pop()
                stack.append(int(float(first) / second))
            else:
                stack.append(int(x))
            print(stack)
        return stack[0]