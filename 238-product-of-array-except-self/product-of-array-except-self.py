class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        n = len(nums)

        ans = [1]*n

        prefix = 1
        sufx = 1

        for i in range(n):
            ans[i] = prefix
            prefix *= nums[i]

        for j in range(n-1, -1, -1):
            ans[j] *= sufx
            sufx *= nums[j]
        return ans    