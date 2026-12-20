class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0

        # Use set to see if current char is a repeating character
        seen = set()
        length = 1
        l = r = 0

        while r < len(s):
            # If we hit a duplicate char in the window, keep shrinking the window from the left
            # until there are no duplicate characters in the window
            while s[r] in seen:
                seen.remove(s[l])
                l += 1
            
            # Add s[r] to seen if:
            # 1. s[r] is not in seen
            # 2. s[r] was removed from seen while shrinking the window, so we must add it back
            seen.add(s[r])
            
            # Calculate the max length
            # l and r are zero indexed, so for a window from l = 0 to r = 0, the length must be
            # one, so add +1
            length = max(length, (r - l) + 1)
            r += 1
            
        return length