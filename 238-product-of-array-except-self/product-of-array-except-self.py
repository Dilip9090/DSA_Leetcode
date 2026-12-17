class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        n = len(nums)
        ans = [1]*n

        pre = 1
        suf = 1

        for i in range(n):
            ans[i] = pre
            pre *= nums[i]
        for i in range(n-1, -1, -1):
            ans[i] *= suf
            suf *= nums[i]
        return ans        