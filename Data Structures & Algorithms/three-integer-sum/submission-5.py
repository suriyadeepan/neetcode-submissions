class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        def twoSum(start: int, end: int, target: int):
            lookup, res = set(), set()
            for i in range(start, end):
                key = target - nums[i]
                pair = tuple(sorted((key, nums[i])))
                if key in lookup and pair not in res:
                    res.add(pair)
                else:
                    lookup.add(nums[i])
            return res

        def twoSum2P(nums, l, r, target):
            pairs = []
            while l < r:
                _sum = nums[l] + nums[r]
                if target == _sum:
                    pairs.append((nums[l], nums[r]))
                    l += 1
                    r -= 1
                    # handle duplication
                    while nums[l] == nums[l-1] and l < r:
                        l += 1
                    while nums[r] == nums[r+1] and l < r:
                        r -= 1

                elif _sum < target:
                    l += 1
                elif _sum > target:
                    r -= 1

            return pairs

        nums = sorted(nums)
        triplets = []
        for i in range(len(nums)):
            # check for duplication
            # ignore first element
            if i > 0 and nums[i-1] == nums[i]:
                continue
            
            pairs = twoSum2P(nums, i+1, len(nums)-1, -nums[i])
            for pair in pairs:
                triplets.append([nums[i], *pair])

        return triplets
