class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        indices = sorted(range(len(position)), key= lambda x: position[x])
        # stack represents the unobstructed time for each car to reach the end. Sorted
        stack = [(target - position[i])/speed[i] for i in indices]
    
        fleets = 0
        while stack:
            lead = stack.pop()
            while stack and stack[-1] <= lead:
                stack.pop()
            fleets += 1

        return fleets
            