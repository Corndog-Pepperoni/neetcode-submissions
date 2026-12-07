class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # Initialize stack
        stack = []

        # The zeros cover for days that do not have a warmer day afterward
        result = [0] * len(temperatures)
        
        # Iterate through each day
        for i in range(len(temperatures)):
            # while stack ensures that an empty stack in the beginning is not accessed (index error)
            # While the current temp is greater than the last day recorded (doesn't have a warmer day if
            # still in stack)
            while stack and temperatures[i] > stack[-1][0]:
                # Get the temp and position of the last day recorded without a warmer day
                number, position = stack.pop()
                # Record number of days before a warmer day for the last day in the stack recorded without
                # a warmer day by taking the difference of the positions of the curr warmer day and the
                # last day recorded without a warmer day
                result[position] = i - position

            # Keep appending the temperatures to see if a warmer day can be found for them later
            stack.append((temperatures[i], i))
        
        # Since result was initiated with zeros, temperatures left in the stack already have 0 days before
        # a warmer day (they do not have a warmer day)
        return result
            