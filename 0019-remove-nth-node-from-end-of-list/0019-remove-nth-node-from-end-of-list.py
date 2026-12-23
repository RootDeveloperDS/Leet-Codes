# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # Phase 1 , get its length
        temp=head
        length=0
        while temp:
            length+=1
            temp = temp.next
        index_to_delete = length-n
        
        #### Phase 2 - delete the index
        if index_to_delete==0: # simply remove the first node
            head = head.next
        else:
            # else , loop and find the correct delete index.
            count=0
            temp=head
            while temp and temp.next:
                #print(temp.next.val)
                count+=1

                if count==index_to_delete: # delete that node
                    #print(temp.next.val,"to delete attach to",temp.next.next)
                    temp.next = temp.next.next
                    break
                temp = temp.next # go next node and inc the

        return head

# T(N) = O(L) time (two passes)
# S(N) = O(1) extra space.

# BETTER IDeA :- If want to push it further, we can solve it in a single pass using a dummy node and two pointers (fast and slow) with a gap of n between them.