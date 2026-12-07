class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        largest = 0

        # For every rectangle
        for i in range(len(heights)):
            # Used to determine real start of rectangles when they can go left
            start = i
            # If we encounter a smaller rectangle
            while stack and heights[i] < stack[-1][1]:
                # Get the index and height of the last rectangle
                index, height = stack.pop()
                # Calculate the area it covers and compare it to the curr largest area
                largest = max(largest, (i - index) * height)
                # Move start to index
                # The next rectangle in heights will be able to go left since the rectangle(s)
                # before it have larger heights (heights[i] < stack[-1][1])
                start = index

            # Use start to record the index of the start of the area of a rectangle's height
            # because it can go left
            stack.append((start, heights[i]))
        
        # Calculate the areas of the rectangles who did not meet a rectangle with a height less
        # than theirs (and therefore are left in the stack after the first loop)
        # For every rectangle in the stack
        for i in range(len(stack)):
            # The width is their start to the end of the length of heights
            # Multiply that by their height to get the curr rectangle's area and compare it to
            # the curr largest area
            largest = max(largest, (len(heights) - stack[i][0]) * stack[i][1])

        return largest