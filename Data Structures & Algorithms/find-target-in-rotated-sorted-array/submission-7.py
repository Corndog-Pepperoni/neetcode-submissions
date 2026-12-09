class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        while l <= r:
            m = (r + l) // 2

            if nums[m] == target:
                return m

            # Check if in left sorted portion
            if nums[m] >= nums[l]:
                # If target > nums[m] and we know we're in the left sorted portion (has bigger vals), move
                # the left pointer since we're on the side with bigger vals and target is demanding even
                # bigger vals

                # If target < nums[l] and we know we're in the left sorted portion (has bigger vals), it
                # means target is smaller than the smallest val in the left sorted portion and we should
                # move to the right side by moving the left pointer
                if target > nums[m] or target < nums[l]:
                    l = m + 1
                # If target <= nums[m] and we know we're in the left sorted portion (has bigger vals), move
                # the right pointer since we're on the side with bigger vals and target is demanding
                # smaller vals

                # If target >= nums[l] and we know we're in the left sorted portion (has bigger vals), it
                # means target is bigger than or equal to the smallest val in the left sorted portion and
                # we should stay on the left side by moving the right pointer
                else:
                    r = m - 1
            # Check if in right sorted portion
            elif nums[m] < nums[r]:
                # If target < nums[m] and we know we're on the right sorted portion (has smaller vals),
                # move the right pointer since we're on the side with smaller vals and target is demanding
                # even smaller vals

                # If target > nums[r] and we know we're on the right sorted portion (has smaller vals), it
                # means target is bigger than the largest val in the right sorted portion and we should
                # move to the left sorted portion by moving the right pointer
                if target < nums[m] or target > nums[r]:
                    r = m - 1
                # If target >= nums[m] and we know we're on the right sorted portion (has smaller vals),
                # move the left pointer since we're on the side with smaller vals and target is demanding
                # bigger vals

                # If target <= nums[r] and we know we're on the right sorted portion (has smaller vals), it
                # means target is less than or equal to the largest val in the right sorteed portion and we
                # should stay on the right side by moving the left pointer
                else:
                    l = m + 1
        
        return -1
