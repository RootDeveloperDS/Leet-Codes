class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = {}
        for elem in arr:
            freq[elem] = freq.get(elem, 0) + 1
        # dis_elms = [s for s in arr if freq[s] == 1]
        # return dis_elms[k - 1] if len(dis_elms) >= k else ""

        # we can also do like above, but this takes no extra array.
        for s in arr: 
            if freq[s] == 1: # count back, from the valid distincts elems, and when k reaches 0 , means we are at the element.
                k -= 1
                if k == 0:
                    return s
        
        return "" # if we looped and we cannot counted back to k = 0 , means the available distinct elem < k 

# T(N) = O(N)
# S(N) = O(u) # u = number of unique elems.