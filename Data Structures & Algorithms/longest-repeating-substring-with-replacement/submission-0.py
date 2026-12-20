class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # We dont care about the letters themselves, we care about the most frequently occuring one
        # k tells us how many of a different character(s) we can replace with the most frequently occuring character
        # Keep increasing the window until the length of the window minus the most frequent character amount (gives how many characters in the window need replacing) exceeds the number of given replacements k
        # At that point, shrink the window (continuously reevaluating the most frequent character) until the condition is met
        l = 0
        length = 0
        chars = defaultdict(int)

        for r in range(len(s)):
            chars[s[r]] += 1
            mostFrequent = max(chars.values())

            while ((r - l) + 1) - mostFrequent > k:
                chars[s[l]] -= 1
                l += 1
            
            length = max(length, r - l + 1)
        
        return length


