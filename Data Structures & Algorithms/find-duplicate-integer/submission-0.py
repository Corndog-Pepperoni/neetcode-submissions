class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow, fast = 0, 0

        # Find cycle
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break

        slow2 = 0

        # Find entrance of cycle, which is the duplicate num
        while slow != slow2:
            slow = nums[slow]
            slow2 = nums[slow2]
        
        return slow