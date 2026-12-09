class Solution:
    def findMin(self, nums: List[int]) -> int:
        # Put random num from nums as the minimum
        minimum = nums[0]
        l, r = 0, len(nums) - 1
        
        while l <= r:
            m = (r + l) // 2
            minimum = min(minimum, nums[m])
            
            # If the subarray is sorted
            if nums[l] < nums[r]:
                return min(minimum, nums[l])
            # Indicates m is on the left side
            # Search the right side so that we potentially find a smaller number
            elif nums[m] >= nums[l]:
                l = m + 1
            # Indicates m is on the right side
            # Search the left in case there are more values in the right side that are smaller
            else:
                r = m - 1

        return minimum