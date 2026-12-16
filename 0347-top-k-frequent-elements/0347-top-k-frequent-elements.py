import heapq
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        ############ COUNT OCCURANCE
        mapp = {}
        # count the occurance of exact numbers
        for num in nums:
            mapp[num] = mapp.get(num,0) + 1
        #print(mapp)


        ######### CREATING HEAP AND GETING THE TOP K ELEMENTS.
        # push it to the min heap.
        heap = []
        for num, freq in mapp.items():
            # it looks at index 0 first, and only checks index 1 if index 0 is a tie.
            heapq.heappush(heap, (freq, num)) # python sort by freq , not num 
            if len(heap) >k:
                heapq.heappop(heap)

        #print(heap)

        return [num for freq ,num in heap]


