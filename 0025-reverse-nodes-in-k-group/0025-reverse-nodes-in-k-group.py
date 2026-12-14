# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        if k==1:
            return head

        length = 0; temp = head
        while temp:
            temp = temp.next; length+=1
        
        #########
        
        # dummy node # Dummy node eliminates edge cases for the first group
        dummy = ListNode(0,head)
        group_prev = dummy

        #OUTER: loop this much time only.
        for _ in range(length // k):
            # assume this group as current group , and set the prev group to dumy.
            group_start = group_prev.next
            prev        = None
            curr        = group_start

            # normal reversal k times.
            for _ in range(k):
                nxt       = curr.next
                curr.next = prev
                # so set vars for next one node
                prev      = curr
                curr      = nxt

            # Runs standard linked list reversal k times (prev = None, curr = group_start).
            # When the inner loop finishes:
            #    - prev is sitting on the new head of the reversed group ([2]).
            #    - curr is sitting on the first node of the next group ([3])

            # SO,. Re-stitch front and back, then advance group_prev
            # Old head (now tail) -> next group's start
            group_start.next = curr # eg. group start was [1] and now [1]->[3]
            # Previous group's tail -> new head
            group_prev.next = prev #prevous group [dummy] -> [2]

            group_prev = group_start # prev reversed group's tail [1].


        return dummy.next

        # Visualisation here:-    https://github.com/user-attachments/assets/8480df20-865a-4a01-80d6-c87caac36e64



