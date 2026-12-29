class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = [1] * len(nums)
        suffix = 1

 
        for i in range(1, len(nums)):
            result[i] = result[i-1] * nums[i-1]

        for j in range(len(nums) -2, -1, -1):
            suffix = suffix * nums[j+1]
            result[j] = result[j] * suffix


        return result