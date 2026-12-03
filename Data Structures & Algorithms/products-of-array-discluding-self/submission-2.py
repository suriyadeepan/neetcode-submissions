class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)

        prefix = 1
        for i in range(len(nums)):
            # set prefix to result
            res[i] *= prefix
            # update prefix
            prefix *= nums[i]

        suffix = 1
        for i in range(len(nums)-1, -1, -1):
            # multiply prefix array with suffix
            res[i] *= suffix
            # update suffix
            suffix *= nums[i]

        return res
