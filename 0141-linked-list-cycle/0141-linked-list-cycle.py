# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # Floyd's Tortoise and Hare Algo. 

        if not head: # if head is null
            return False

        slow = head
        fast = head.next
        while slow != fast: # till they meet 
            if not fast or not fast.next:
                return False # fast.next or fast, is null means list ended, NO Cycle.

            slow = slow.next
            fast = fast.next.next

        return True # loop broke means slow and fast must have meet.

# T(N) = O(N)
# S(N) = O(1)