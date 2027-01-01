class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        longest = 0
        for num in nums:
            if num-1 in nums: # We don't even consider ones that could be in the middle of a sequence.
                continue
            curr = 1
            while num+1 in nums:
                curr+=1
                num+=1
            if curr > longest:
                longest = curr

        return longest

        