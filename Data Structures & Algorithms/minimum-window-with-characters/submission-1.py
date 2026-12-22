class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # CORE IDEA: keep adding chars to the window until you have what you need
        # Once you have what you need, see if you can shrink the window to get an even smaller
        # result
        # If at some point you shrink the window and you no longer have what you need, add
        # chars to the window that may eventually fulfill what is needed
        if t == '':
            return ''

        # Create char frequency hash map of t and the window
        tCount, window = {}, {}
        for char in t:
            # .get searches for the key and if the key doesn't exist, it returns the second
            # argument
            tCount[char] = 1 + tCount.get(char, 0)

        # Instead of repeatedly checking every required character's frequency:
        # have = number of distinct chars whose required frequencies are satisfied
        # need = number of distinct chars in t
        # The window is valid when have == need
        have, need = 0, len(tCount)

        # Convention to use -1 as uninitialized indices
        shortestIndices, shortestLength = [-1, -1], float("inf")

        l = 0
        for r in range(len(s)):
            rightChar = s[r]
            window[rightChar] = 1 + window.get(rightChar, 0)

            # Increment have when a required char reaches its required frequency.
            # Use == instead of >= to avoid counting the same satisfied char multiple times.
            if rightChar in tCount and window[rightChar] == tCount[rightChar]:
                have += 1

            # If we have what we need, then see if you can shrink the window to get an even
            # smaller result
            # As soon as we don't have what we need, it means we have to look for and add
            # chars to the window that may fulfill having what we need by moving the right
            # pointer
            while have == need:
                length = r - l + 1
                # If a shorter valid window was found, set the new shortest indices and length
                if length < shortestLength:
                    shortestIndices, shortestLength = [l, r], length
                
                leftChar = s[l]
                window[leftChar] -= 1
                # If removing the leftmost char causes its frequency to fall below its
                # required frequency, decrement have because the window is no longer valid.
                if leftChar in tCount and window[leftChar] < tCount[leftChar]:
                    have -= 1
                
                l += 1
        
        l, r = shortestIndices
        return s[l:r + 1] if shortestLength != float('inf') else ''
            


