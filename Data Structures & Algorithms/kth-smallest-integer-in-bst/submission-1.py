# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        smallest = []

        def getSmallest(node):
            if not node:
                return None
            
            getSmallest(node.left)
            smallest.append(node.val)
            getSmallest(node.right)
        
        getSmallest(root)

        return smallest[k-1]