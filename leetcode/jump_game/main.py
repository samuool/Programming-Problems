class Solution:
    def canJump(self, nums: list[int]) -> bool:
        return canJumpRoutine(nums, 0)
def canJumpRoutine(nums: list[int], i: int) -> bool:
    jump_range: int = i + nums[i]
    if(jump_range >= len(nums) - 1):
        return True
    j:int  = i+1
    while(j < i+nums[i] + 1):
        # Take the jump to the more optimal position
        if(jump_range <= j + nums[j]):
            return canJumpRoutine(nums, j)
        j = j+1
    return False
