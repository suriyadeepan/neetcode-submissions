class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hm = {}
        for i in range(len(nums)):
            key = target - nums[i]
            if key in hm:
                return [hm[key], i]
            hm[nums[i]] = i

        