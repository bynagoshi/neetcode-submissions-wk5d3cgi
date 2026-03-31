class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for c in s:
            if c == ')':
                if not stack: 
                    return False
                popped = stack.pop()
                if popped != '(':
                    return False
            elif c == '}': 
                if not stack: 
                    return False
                popped = stack.pop()
                if popped != '{':
                    return False
            elif c == ']':
                if not stack: 
                    return False
                popped = stack.pop()
                if popped != '[':
                    return False
            else:
                stack.append(c)
        if stack:
            return False
        else:
            return True
