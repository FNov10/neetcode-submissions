class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums_hash = self.create_counter(nums)
        final = []
        for i in range(k):
            maxx = max(nums_hash, key=nums_hash.get)
            final.append(maxx)
            nums_hash.pop(maxx, None)
        return final


    def create_counter(self, nums: List[int]) -> dict[int, int]:
        final = {}
        for num in nums:
            final[num] = final.get(num, 0) + 1
        return final
        