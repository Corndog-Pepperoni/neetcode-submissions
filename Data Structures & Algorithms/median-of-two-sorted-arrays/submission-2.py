class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # Ensure nums1 is bigger in size
        if len(nums2) < len(nums1):
            nums1, nums2 = nums2, nums1

        # Calculate half to determine middle of nums1 and nums2 combined for median calculation
        total = len(nums1) + len(nums2)
        half = total // 2
        l, r = 0, len(nums1) - 1

        # There's a gauranteed median so keep looping until it is found
        while True:
            # Middle of nums1
            m = (l + r) // 2
            # Middle of nums2
            # For -2, say half = 5 and m = 1
            # m = 1 means you take indices 0 and 1, so 2 elements (we still need 5 - 2 = 3 elements)
            # n needs to be at index 2 to get those 3 elements
            # (half - (m + 1)) - 1
            n = half - m - 2

            # Get the last num of the left partition and and the first num of the right partition for nums1
            # If m ever goes neg, it means we are out of bounds
            left_partition1 = nums1[m] if m >= 0 else float("-inf")
            # If m + 1 (since m is the end of the left partition, the val next to it is the beginning of
            # the right partion) exceeds the max index of nums1, it means we are out of bounds
            right_partition1 = nums1[m + 1] if (m + 1) < len(nums1) else float("inf")

            # Get the last num of the left partition and and the first num of the right partition for nums2
            # If n ever goes neg, it means we are out of bounds
            left_partition2 = nums2[n] if n >= 0 else float("-inf")
            # If n + 1 (since n is the end of the left partition, the val next to it is the beginning of
            # the right partion) exceeds the max index of nums2, it means we are out of bounds
            right_partition2 = nums2[n + 1] if (n + 1) < len(nums2) else float("inf")

            # Two conds must pass in order to reach the median:
            # 1. The highest val of the left partition of nums1 must be less than or equal to the first val
            #    of the right partition of nums2
            # 2. The highest val of the left partition of nums2 must be less than or equal to the first val
            #    of the right partition of nums1
            # These conditions ensure that if nums1 and nums2 merged, we would be at the index needed to
            # calculate the median
            # If either conditions fail, we must resize the left and right partitions of both nums by
            # adjusting the partitions of nums1

            # If the highest val of the left partition of nums1 does not follow increasing order if nums1
            # and nums2 merged
            if left_partition1 > right_partition2:
                # The movements of l and r influence where the left partition of nums1 ends
                # (determined by m)
                r = m - 1
            # If the highest val of the left partition of nums2 does not follow increasing order if nums1
            # and nums2 merged
            elif left_partition2 > right_partition1:
                # The movements of l and r influence where the left partition of nums2 ends
                # (determined by m)
                l = m + 1
            # Both conditions req to meet the median pass
            else:
                # If the length of nums1 and nums2 combined is even, we have to add two vals and divide two
                if (len(nums1) + len(nums2)) % 2 == 0:
                    # We know that if nums1 and nums2 were merged and sorted, the first num would be the
                    # highest num of the left partitions when combined
                    num1 = max(left_partition1, left_partition2)
                    # We know that if nums1 and nums2 were merged and sorted, the second num would be the
                    # lowest num of the right partitions when combined
                    num2 = min(right_partition1, right_partition2)

                    return (num1 + num2) / 2
                else:
                    # If odd, take the middle val
                    # How middle val is found:
                    # - If the length of the two nums combined was odd, half would have .5, but because it
                    #   is floor divided, it goes down to 2 (Since array indexes only take whole nums)
                    # - Therefore, in the end, the last element of the left partition will be one index
                    #   away from the middle (the smallest val of the right paritions)
                    # - Ex: say the length is 5
                    # - The middle index is 2 (zero indexed: 0, 1, 2), half is 2.5 and rounds down to 2
                    #   (NOT zero indexed: 0, 1), making the last index of the left partition be 1 away
                    #   from the actual index of the middle, and therefore we reach the middle by moving to
                    #   the next val, the first val of the right partition
                    return min(right_partition1, right_partition2)

