class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # maintain a set of elements in nums
        numSet = set(nums)
        # init extrema variable
        longest = 0

        for n in nums:
            # check if its a starter
            if n-1 in numSet:
                # skip non-starters
                continue

            # work with starter
            count = 1
            while n+1 in numSet:
                n += 1
                count += 1

            # update extrema variable
            longest = max(longest, count)
        
        return longest