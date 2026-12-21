class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ''

        l = r = 0
        # Convention to use -1 as uninitialized indices
        shortestIndices, shortestLength = [-1, -1], float('inf')

        # Set up char frequencies
        windowCharFrequency = defaultdict(int)
        tCharFrequency = defaultdict(int)
        for char in t:
            tCharFrequency[char] += 1
        
        while r < len(s):
            # Add curr char to window frequency if its in t
            if s[r] in tCharFrequency:
                windowCharFrequency[s[r]] += 1
            # Decrease the window if l is behind or at r AND:
            # 1. The leftmost char is not in t
            # 2. There's an extra char in the window frequency that is in t but is not needed
            #  - In that case, only shrink the window if we can afford to decrement a char
            #  from the window frequency
            #  - Ex: a bonus 'x' was added to the window frequency but only 1 is req, so check
            #  if l is on an 'x' and in that case we can sacrifice it and still have a valid
            #  window
            while l <= r and (s[l] not in tCharFrequency or windowCharFrequency[s[l]] > tCharFrequency[s[l]]):
                if s[l] in tCharFrequency:
                    windowCharFrequency[s[l]] -= 1
                l += 1
            
            # If the window has chars in t that are more than or equal to what is req in
            # frequency AND the curr length of the window is shorter than the stored shortest
            # length
            if all(windowCharFrequency[char] >= tCharFrequency[char] for char in tCharFrequency) and (r - l + 1) < shortestLength:
                shortestIndices = [l, r]
                shortestLength = r - l + 1
            r += 1

        l, r = shortestIndices
        return s[l: r + 1]