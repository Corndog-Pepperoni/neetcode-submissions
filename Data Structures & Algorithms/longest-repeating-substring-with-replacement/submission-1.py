class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # We don't care about the letters themselves, we care about the amount of the most 
        # frequently occuring one
        # k tells us how many of a different character(s) we can replace with the most
        # frequently occuring character
        # Keep increasing the window until the length of the window minus the most frequent
        # character amount (gives how many characters in the window need replacing) exceeds the
        # number of given replacements k
        # At that point, shrink the window until the condition is met

        # Set the left pointer, the length of the window, and the mostFrequent letter amount
        l = length = mostFrequent = 0
        chars = defaultdict(int)

        # Set the right pointer
        for r in range(len(s)):
            # Increment its respective char's amount
            chars[s[r]] += 1
            # Find the most frequent char amount in the window
            mostFrequent = max(mostFrequent, chars[s[r]])

            # Shrink the window from the left until length - frequency <= k
            # length - frequency gives the amount of chars in the window that need replacing
            # If it exceeds k replacements, the window is invalid and it needs to shrink until
            # the condition is met
            while ((r - l) + 1) - mostFrequent > k:
                chars[s[l]] -= 1
                l += 1
            
            # Calculate max length window possible
            length = max(length, r - l + 1)
        
        return length


