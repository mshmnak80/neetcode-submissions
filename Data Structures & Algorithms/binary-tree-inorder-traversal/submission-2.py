# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# class Solution:
#     def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
#         if not root:
#             return []
            
#         return self.inorderTraversal(root.left) + [root.val] + self.inorderTraversal(root.right)



#another way with helper function
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        l1 = []
        
        def inOrder(node):
            if not node:
                return    
            inOrder(node.left)
            l1.append(node.val)
            inOrder(node.right)
        inOrder(root)
        return l1