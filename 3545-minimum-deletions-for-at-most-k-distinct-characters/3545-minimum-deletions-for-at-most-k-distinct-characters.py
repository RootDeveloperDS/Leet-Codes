from collections import Counter
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = Counter(s).values()
        # print(Counter(s).values())
        # make the frequency array showing the freq of all the chars.
        freq = sorted(freq) 
        print(freq)

        # calc extra = groups to remove
        extra = len(freq) - k # to remove them.
        if extra <= 0 :
            return 0 # no deletions needed.

        return sum(freq[:extra]) # sum the first extra letters with smallest freqs to delete them, go. 
        

