class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # s1 can appear in s2 in any order as long as they are consecutive
        # We are looking at a window of size s1 strictly
        # Shift the window, constantly evaluating whether the chars in the window are the chars
        # that appear in s1
        # If at some point that is true, return true and stop the program
        # otherwise, keep shifting the window

        # length of s1 must be less than or equal to length of s2
        if len(s1) > len(s2):
            return False

        # The window size is the length of s1 because we're looking for a permutation of s1 in
        # s2
        windowSize = len(s1)

        # Create character frequency arrays for both
        windowCharFrequency = [0] * 26
        s1CharFrequency = [0] * 26

        # Evaluate character frequency of s1 and the first window
        for i in range(windowSize):
            windowCharFrequency[ord(s2[i]) - ord('a')] += 1
            s1CharFrequency[ord(s1[i]) - ord('a')] += 1

        # Check if they match
        if windowCharFrequency == s1CharFrequency:
            return True
        
        # As you move the window, increment the new char in the new window and decrement the
        # last char from the 1st window in the window frequency array
        for r in range(windowSize, len(s2)):
            windowCharFrequency[ord(s2[r]) - ord('a')] += 1
            windowCharFrequency[ord(s2[r - windowSize]) - ord('a')] -= 1

            # Check if their is a permutation
            if windowCharFrequency == s1CharFrequency:
                return True

        # If no permutation was found after using a sliding window, return False
        return False