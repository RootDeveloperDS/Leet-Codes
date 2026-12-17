class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        # using the default dict, so there is no KerError if the key is not on the dictionary.
        # defaultdict(set) auto-creates an empty set() when a missing key is accessed.
        # Avoids KeyError and replaces the manual: if r not in rows: rows[r] = set()
        rows = defaultdict(set)
        cols = defaultdict(set)
        square = defaultdict(set) # create the, dictionary as { (1,2) : {0,3,2} }, i.e square location.
        
        for r in range(9):
            for c in range(9):
                if board[r][c]==".":
                    continue
                if ( board[r][c] in rows[r] 
                    or board[r][c] in cols[c] or
                    board[r][c] in square[ (r//3  , c//3) ] ):
                    return False
                # if r not in rows:
                #     rows[r] = set() # create the {r:{}}, i.e empty {key : set()}
                # if c not in cols:
                #     cols[c] = set()
                rows[r].add(board[r][c])
                cols[c].add(board[r][c])
                square[(r//3,c//3)].add(board[r][c])
                #print(rows, square)

        return True

# T(N) = O(N) since board is const, both are technically O(1)
# S(N) = O(N)