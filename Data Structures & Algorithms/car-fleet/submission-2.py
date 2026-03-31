class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        cars = [(p,s) for p,s in zip(position, speed)]
        cars.sort(key=lambda x: x[0], reverse=True)

        for x in range(len(cars)):
            time = (target - cars[x][0]) / cars[x][1]
            if not stack or stack[-1] < time:
                stack.append(time)

        return len(stack)
