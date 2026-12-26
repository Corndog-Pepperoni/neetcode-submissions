class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # BUCKET SORT

        # Map the counts since they are bounded by the length of nums
        # Mapping every num in nums poses an issue of what array size to use since the nums
        # are unbounded
        count = {}
        # Set up char frequency array based on count
        freq = [[] for i in range(len(nums) + 1)]

        for num in nums:
            count[num] = 1 + count.get(num, 0)
        
        # .items() returns key val pairs of a dict as a tuple
        # Build char frequency array based on count
        for num, cnt in count.items():
            freq[cnt].append(num)

        # Build the result
        res = []
        # Count in reverse to process the highest counts first
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                res.append(num)
                # Keep adding the most frequent elements until we reach k elements
                if len(res) == k:
                    return res