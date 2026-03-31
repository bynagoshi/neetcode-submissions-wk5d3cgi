class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for x in s:
            if x == "(" or x == "{" or x == "[":
                stack.append(x)
            elif not stack:
                return False
            if x == ")":
                if stack[-1] == "(":
                    stack.pop()
                else:
                    return False
            elif x == "}":
                if stack[-1] == "{":
                    stack.pop()
                else:
                    return False
            elif x == "]":
                if stack[-1] == "[":
                    stack.pop()
                else:
                    return False
        if not stack:
            return True
        else:
            return False
            