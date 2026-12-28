class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for index, num in enumerate(nums):
            sol = target - num
            if sol in hashmap:
               return [hashmap[sol],index]
            hashmap[num] = index


        