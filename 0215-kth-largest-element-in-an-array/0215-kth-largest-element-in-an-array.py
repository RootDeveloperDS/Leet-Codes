import heapq
class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        heap=[]
        for num in nums:
            # heapq rearranges a standard Python list as min heap heap[0].
            if len(heap)<k:# push until heap holds the k elements.
                heapq.heappush(heap, num)

            # heap 0 remains the smallest of the k elements in heap. 
            elif num > heap[0]: # num > smalest_element
                # inserts num and ejects the old heap[0].
                heapq.heappushpop(heap, num)

        return heap[0] # return smallest elem from the k min heap.

# Time Complexity: O(N log k), iterate N time, adjust take O(log k).
# Space Complexity: O(k)