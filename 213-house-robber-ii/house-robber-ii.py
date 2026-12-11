class Solution(object):
    def rob(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        if n == 0:
            return 0
        if n == 1:
            return nums[0]
        arr1 = []
        arr2 = []

        for i in range(n):
            if i != 0:
                arr1.append(nums[i])
            if i != (n-1):
                arr2.append(nums[i])
        return max(self.find(arr1), self.find(arr2))

    def find(self, arr):
        n = len(arr)
        prev = arr[0]
        prev2 = 0

        for i in range(1,n):
            take = arr[i]
            if i > 1:
                take += prev2
            nottake = 0 + prev
            curr = max(take,nottake) 
            prev2 = prev
            prev = curr
        return prev       