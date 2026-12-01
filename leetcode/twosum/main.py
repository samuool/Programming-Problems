class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        sum_dict: dict[int, int] = {}
        for i in range(len(nums)):
            if(target - nums[i] in sum_dict):
                return [sum_dict[target - nums[i]], i]
            sum_dict[nums[i]] = i
        return []
        
