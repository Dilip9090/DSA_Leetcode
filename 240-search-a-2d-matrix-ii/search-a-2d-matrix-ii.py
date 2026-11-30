class Solution(object):
    def searchMatrix(self, mat, target):
        """
        :type matrix: List[List[int]]
        :type target: int
        :rtype: bool
        """
        n = len(mat)
        m = len(mat[0])

        row = 0
        col = m - 1

        while row < n and col >= 0:
            if mat[row][col] == target:
                return True
            elif mat[row][col] < target:  
                row += 1
            else:
                col -= 1
        return False              
    
    
    
    #     n = len(mat)
    #     m = len(mat[0])
    #     ans = False
    #     for i in range(n):
    #         if mat[i][0] <= target and target <= mat[i][n-1]:
    #             ans = self.findthe(mat[i],target)
    #         if ans == True:
    #             return ans
    #     return ans

    # def findthe(self, arr, x):
    #     n = len(arr)

    #     low = 0
    #     high = n - 1

    #     while low <= high:
    #         mid = (low + high) // 2
    #         if arr[mid] == x:
    #             return True
    #         elif arr[mid] < x:
    #             low = mid + 1
    #         else:
    #             high = mid - 1
    #     return False            
        
        
        # n = len(mat)
        # m = len(mat[0])

        # for i in range(n):
        #     for j in range(m):
        #         if mat[i][j] == target:
        #             return [i,j]
        # return False            