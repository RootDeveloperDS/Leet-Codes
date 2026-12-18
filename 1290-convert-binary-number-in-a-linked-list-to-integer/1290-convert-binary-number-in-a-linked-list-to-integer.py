# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def getDecimalValue(self, head: ListNode | None) -> int:
        # O(N) and O(N) space and time.
        num = []
        temp = head
        while temp: # extract the num, and return its decimal number
            num.append(str(temp.val))
            temp = temp.next

        return(int("".join(num), 2))

