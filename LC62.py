class Solution(object):
    def uniquePaths(self, m, n):
        
        dp = [[1] * n for _ in range(m)] # Builds a m x n matrix with 1's in every entry
        
        for i in range(1, m): # Loops over the rows, skipping row 0 (base case)
            for j in range(1, n): # Loops over the columns, skipping column 0 (base case)
                dp[i][j] = dp[i - 1][j] + dp[i][j - 1] # The robot can only move down or right, so it reaches (i, j), either from the cell above or the cell to the left.
        
        return dp[m - 1][n - 1] #total number of unique paths

# 
# Complexity is O(m x n), two nested loops and is O(n^2) if the matrix is a square.
# Space is O(m x n) for the table. 
#
# Base case is if the table is either only one row or only column,
# because then it can only move one direction so it is 1 since there is only one path.
# 
