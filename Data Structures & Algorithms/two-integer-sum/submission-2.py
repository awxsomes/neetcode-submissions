class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        table = {}
        for i in range(len(nums)):
            
            looking = target-nums[i]
            if looking in table:
                return [table[looking], i]
            else:
                table[nums[i]] = i