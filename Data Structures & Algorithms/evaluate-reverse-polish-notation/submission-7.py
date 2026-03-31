class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for x in tokens:
            if x == '+':
                stack.append(stack.pop() + stack.pop())
            elif x == '-':
                stack.append(-1*stack.pop() + stack.pop())
            elif x == '*':
                stack.append(stack.pop() * stack.pop())
            elif x == '/':
                a = stack.pop()
                b = stack.pop()
                print(int(float(b)/a))
                stack.append(int(b/a))
            else:
                stack.append(int(x))
        return stack[0]