class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = collections.deque()
        windowMaxes = []

        for r in range(len(nums)):
            # Ensure the deque is decreasing
            # If the rightmost num in the window is > the max val in the deque, then we no
            # longer need that val to find the max of the window
            while q and nums[r] > nums[q[-1]]:
                q.pop()
            q.append(r)

            # If the curr max val stored in the deque is out of bounds of the window, pop it
            if q[0] < r - k + 1:
                q.popleft()

            # If the window is the appropriate size
            if r + 1 >= k:
                windowMaxes.append(nums[q[0]])

        return windowMaxes
