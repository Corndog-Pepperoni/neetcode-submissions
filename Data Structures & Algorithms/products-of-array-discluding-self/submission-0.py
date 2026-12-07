class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Initialize products
        products = [1] * len(nums)

        # Calculate prefixes
        prefix = 1
        for i in range(len(nums)):
            # Append first then recalculate so we don't include the current val in nums
            # Each position in products represents the product of all the numbers before the current val
            products[i] = prefix
            prefix *= nums[i]

        # Calculate postfixes
        postfix = 1
        for i in range(len(nums) - 1, -1, -1):
            # Append first then recalculate for the same reason as the prefix
            # Multiply the prefix for the current val by the postfix
            # Every position in products now represents the product of the array except for itself
            products[i] *= postfix
            postfix *= nums[i]

        return products
