class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        l = r = 0
        q = collections.deque()
        windowMaxes = []

        while r < len(nums):
            # Ensure the deque is decreasing
            # If the rightmost num in the window is > the max val of the deque, then we no
            # longer need those vals to find the max of that window
            while q and nums[r] > nums[q[-1]]:
                q.pop()
            q.append(r)

            # If the curr max val stored in the deque is out of bounds of the window, pop it
            if l > q[0]:
                q.popleft()

            # If the window is the appropriate size
            if r + 1 >= k:
                windowMaxes.append(nums[q[0]])
                l += 1  # Ensures the window stays size k
            r += 1

        return windowMaxes
