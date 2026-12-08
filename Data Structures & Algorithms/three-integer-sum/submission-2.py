class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # Immediately return nums of size less than the require answer array length
        if len(nums) < 3:
            return []
        
        # Sort nums for finding sum problems
        nums.sort()
        solutions = []
        
        # Left pointer
        for l in range(len(nums)):
            # Once the left pointer passes 0 in the sorted array, we will only be looking at pos vals,
            # which we can't make a zero out of
            if nums[l] > 0:
                break

            # Prevent duplicates by incrementing until a new, unique val is reached
            if l and nums[l] == nums[l - 1]:
                continue

            # Initiate right and middle pointers
            # These two pointers act as pointers for a twosum problem for array from the left pointer to
            # the right pointer
            r = len(nums) - 1
            m = l + 1
            
            # Run twosum
            while m < r:
                if nums[l] + nums[m] + nums[r] > 0:
                    r -= 1
                elif nums[l] + nums[m] + nums[r] < 0:
                    m += 1
                else:
                    # Append the found solution
                    solutions.append([nums[l], nums[m], nums[r]])
                    
                    # Increment the middle and right pointers inward to prevent duplicates
                    m += 1
                    r -= 1

                    # If a duplicate can still be made since the val after incrementing the middle pointer
                    # is the same, continue incrementing until a new, unique val is reached
                    # Also consider the middle pointer passing the right pointer, which means we will be
                    # looking at duplicate values except the middle and right pointers will swap vals
                    while m < r and nums[m] == nums[m - 1]:
                        m += 1

                    # If a duplicate can still be made since the val after incrementing the right pointer
                    # is the same, continue incrementing until a new, unique val is reached
                    # Also consider the middle pointer passing the right pointer, which means we will be
                    # looking at duplicate values except the middle and right pointers will swap vals
                    while m < r and nums[r] == nums[r + 1]:
                        r -= 1

        return solutions

        