class Solution:
    def countNegatives(self, grid: list[list[int]]) -> int:
        count = 0
        for m in range(len(grid)):
            for n in range(len(grid[0])):
                if grid[m][n]<0:
                    count +=1
        
        return count
