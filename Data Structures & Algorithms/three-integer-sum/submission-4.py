class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        valid = []
        nums.sort()
        for ind, num in enumerate(nums):
            if num > 0:
                break
            if ind > 0 and num == nums[ind-1]:
                continue
            l, r = ind + 1, len(nums)- 1
            while l < r:
                tsum = num + nums[l] + nums[r]
                if tsum == 0:
                    valid.append([num, nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1
                elif tsum > 0:
                    r -= 1
                elif tsum < 0:
                    l += 1
        return valid