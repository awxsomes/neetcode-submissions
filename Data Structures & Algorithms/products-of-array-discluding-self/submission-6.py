class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # forward = [1] * len(nums)
        # backward = [1] * len(nums)

        # for i in range(1, len(nums)):
        #     forward[i] = forward[i-1] * nums[i-1]

        # for i in range(len(nums)-2, -1, -1):
        #     backward[i] = backward[i+1] * nums[i+1]
        # res = [0] * len(nums)
        # for i in range(len(forward)):
        #     res[i] = backward[i] * forward[i]
        # return res
        res = [1] * len(nums)
        pre = 1
        for i in range(len(nums)):
            res[i] = pre
            pre *= nums[i]
        post = 1
        for i in range(len(nums)-1,-1,-1):
            res[i] *= post
            post *= nums[i]
        return res