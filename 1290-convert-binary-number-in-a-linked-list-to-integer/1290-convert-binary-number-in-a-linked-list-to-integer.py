# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def getDecimalValue(self, head: ListNode | None) -> int:
        # Simple, 
        # O(N) and O(N), space and time.
        """
        num = []
        temp = head
        while temp: # extract the num, and return its decimal number
            num.append(str(temp.val))
            temp = temp.next

        return(int("".join(num), 2))
        """

        # Bit manipulation.
        # O(N) and O(1), time and space
        ans = 0
        while head:
            # shifts the ans by one bit and add the value to the once position. 
            # eg. 0010 | 1 =  0011   , here | = OR (acting as "+" addition)
            ans = ans << 1 | head.val
            head = head.next
        
        return ans


