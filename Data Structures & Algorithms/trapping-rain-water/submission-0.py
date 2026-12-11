class Solution:
    def trap(self, height: List[int]) -> int:
        # Cannot calculate water
        if len(height) < 3:
            return 0
        
        # Set water count and left pointer
        water = 0
        l = 0

        # Until the left pointer reaches the end of the list
        while l < len(height) - 1:
            # Find the first wall by seeing if the next wall is smaller
            if height[l + 1] < height[l]:
                # Set the right pointer, the index of the tallest wall found to the right of l
                # Set scan, which scans for any more walls in case they're taller than the right pointer
                r = l + 1
                scan = r + 1

                # Scan for a larger wall
                while scan < len(height):
                    r = max(r, scan, key=lambda x: height[x])
                    if height[r] >= height[l]:
                        break
                    scan += 1

                # Add the water
                m = l + 1
                while m < r:
                    water += min(height[l], height[r]) - height[m]
                    m += 1
                
                l = r
            else:
                l += 1
        
        return water
