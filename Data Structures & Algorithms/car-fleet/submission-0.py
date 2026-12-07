class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # Merge the the position and speed arrays and sort them in reverse
        # Reverse because it tells which cars are already ahead of each other, allowing us to only consider
        # if another car eventually catches up or not
        # Not doing in reverse means being unsure of whether the car that the initial car collides with
        # remains at its speed or collides with another one
        cars = [(p, s) for p, s in zip(position, speed)]
        cars.sort(reverse=True)
        stack = []

        # For every position and speed in cars
        for p, s in cars:
            # Calculate the time it takes to reach the target
            stack.append((target - p) / s)

            # len(stack) >= 2 prevents index error at the start
            # stack[-1] <= stack[-2] means if the current car ahead arrives at a time <= the one before it,
            # it gaurantees they collided (sketch out graph with their lines and notice that the faster one
            # reaches the target before the slower one and that they intersect before that)
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                # Pop the current car ahead instead of the second car ahead becuase they will both arrive
                # at the same time; no need to pop the second car ahead
                stack.pop()
        
        # Cars that never intersect are seperate fleets
        return len(stack)
