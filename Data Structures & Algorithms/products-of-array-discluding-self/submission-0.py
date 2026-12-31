class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        post_fix = self.create_postfix_array(nums)
        pre_fix = self.create_postfix_array(nums[::-1])[::-1]

        final = []
        for index in range(len(nums)):
            final.append(post_fix[index] * pre_fix[index])

        return final

    def create_postfix_array(self, nums: List[int]) -> List[int]:
        final, index = [1], 1
        curr= 1
        while index<len(nums):     
            curr = curr * nums[index-1]
            final.append(curr)
            index+=1
        return final
