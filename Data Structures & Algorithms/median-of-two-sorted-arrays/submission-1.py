class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # Merge like merge sort
        merge = [] 
        l, r = 0, 0

        while l < len(nums1) and r < len(nums2):
            if nums1[l] < nums2[r]:
                merge.append(nums1[l])
                l += 1
            elif nums1[l] > nums2[r]:
                merge.append(nums2[r])
                r += 1
            else:
                merge.extend([nums1[l], nums2[r]])
                l, r = l + 1, r + 1
            
        merge.extend(nums1[l:])
        merge.extend(nums2[r:])

        # Calculate median
        return merge[len(merge) // 2] if len(merge) % 2 == 1 else sum(merge[((len(merge) // 2) - 1):((len(merge) // 2) + 1)]) / 2


