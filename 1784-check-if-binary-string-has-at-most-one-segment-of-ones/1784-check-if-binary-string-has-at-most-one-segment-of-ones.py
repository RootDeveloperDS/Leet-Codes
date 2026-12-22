class Solution:
    def checkOnesSegment(self, s: str) -> bool:
        '''
        # basic brute force idea.
        zerofound = False

        for ch in s:
            if ch == "0":
                zerofound = True
            else: # must be 1 now
                # if now its 1 , and 0 already occured means
                if zerofound:
                    return False
                
        return True
        '''

        # quick trick.
        # since no loading 0 , means, if 01, found its in mid of the array.
        return "01" not in s
