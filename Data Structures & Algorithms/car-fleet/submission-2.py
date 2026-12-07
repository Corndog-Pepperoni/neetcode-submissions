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
            time = (target - p) / s

            # If theres not enough items in the stack to index into
            # If theres enough and the nearest fleet ahead takes a shorter time to reach target than the
            # curr car
            if not stack or (stack and stack[-1] < time):
                # Append because the current car becomes its own fleet; it will never catch up to the one
                # ahead
                stack.append(time)
        
        return len(stack)