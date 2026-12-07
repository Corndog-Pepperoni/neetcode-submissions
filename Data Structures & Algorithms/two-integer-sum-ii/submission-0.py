class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # Set pointers
        l = 0
        r = len(numbers) - 1

        while l < r:
            # Too big = move right pointer
            if numbers[l] + numbers[r] > target:
                r -= 1
            # Too small = move left pointer
            elif numbers[l] + numbers[r] < target:
                l += 1
            # We have reached target
            else:
                return [l + 1, r + 1]
        
        # No solution
        return []