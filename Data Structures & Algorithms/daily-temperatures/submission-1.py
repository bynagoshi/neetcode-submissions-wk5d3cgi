class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        result = [0]*n
        stack = []

        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][0]:
                temp = stack.pop()
                result[temp[1]] = i- temp[1]
            stack.append((t,i))
        return result