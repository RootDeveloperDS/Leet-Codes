# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        '''
        # 1-. ITERATIVE O(1) space

        temp = root
        while temp:
            # Go right (the split happens deeper on the right).
            if p.val > temp.val and q.val > temp.val:
                temp = temp.right
            # Go left (the split happens deeper on the left).
            elif p.val < temp.val and q.val < temp.val:
                temp = temp.left
            else: # STOP if Anything else (one is smaller and one is larger, or the current node is p or q)
                break
        
        return temp
        '''

        # 2-. RECURSIVE O(H) space

        # check if both are greater than curr node val
        if p.val > root.val and q.val > root.val:
            return self.lowestCommonAncestor(root.right,p,q)

        # check if both are less than root value
        if p.val < root.val and q.val < root.val:
            return self.lowestCommonAncestor(root.left,p,q)

        return root

        
        