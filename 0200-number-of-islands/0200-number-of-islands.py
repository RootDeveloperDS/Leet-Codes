class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        count = 0
        rows = len(grid)
        cols = len(grid[0])
        # floods all its adjacet islands, with the water "0".
        def flood(r,c):
            if r<0 or r>= rows or c <0 or c>=cols:# if any cordinate is out of the grid
                return
            if grid[r][c] == "0":# if already WATER.
                return
            else:        # must be the LAND so flood tha island.
                grid[r][c] = "0"
            # also flood the all joined islands , with the water. , on up, down, left , right
            flood(r+1, c)
            flood(r-1, c)
            flood(r, c+1)
            flood(r, c-1)

        # check for all cell of the grid , and food it , and inrement the count.    
        for i in range(rows):
            for j in range(cols):
                # if its land, then count++ and flood it with water.
                if grid[i][j]=="1":
                    count+=1
                    flood(i, j)

        return count


            
            