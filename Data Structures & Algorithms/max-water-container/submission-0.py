class Solution:
    def maxArea(self, heights: List[int]) -> int:
        area = 0
        l = 0
        r = len(heights) - 1
        
        while l < r:
            # New area calculated by width r - l * height min(heights[l], heights[r])
            area = max(area, (r - l) * min(heights[l], heights[r]))
            # If the right pointer rectangle is taller than the left, then its better to increment the
            # left pointer since its a smaller sacrifice
            # Moving the pointer means we might find a taller rectangle
            if heights[l] < heights[r]:
                l += 1
            # If the left pointer rectangle is taller than the right, then its better to increment the
            # right pointer since its a smaller sacrifice
            # Moving the pointer means we might find a taller rectangle
            else:
                r -= 1

        return area
        