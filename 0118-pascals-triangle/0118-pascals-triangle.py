class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        ans = [0] * numRows  # empty array.

        for row in range(numRows):
            # create empty inside inside row index.
            ans[row] = [0] * (row + 1)  
            
            for col in range(row + 1):
                if col == 0 or col == row:
                    # must on the far ends, put 1.
                    elem = 1
                else:
                    # take the above, 2 elems sum and choose as element.
                    elem = ans[row - 1][col] + ans[row - 1][col - 1]

                # add the element in our [row,col]
                ans[row][col] = elem

        return ans
