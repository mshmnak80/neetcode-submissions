# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findMinNode(self,root):
        curr = root
        while curr and curr.left:
            curr = curr.left
        
        return curr
        
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        
        if not root:
            return None
        
        #traverse the tree
        if key < root.val:
            root.left = self.deleteNode(root.left,key)
        elif key > root.val:
            root.right = self.deleteNode(root.right,key)
        #we found node
        else:
            if not root.left:
                return root.right
            elif not root.right:
                return root.left
         
            else:
                # two childs left and right find minimum value from right side 
                #and replace the parent or root and then delete the min
                # find min val in right subtree
                min = self.findMinNode(root.right)
                root.val = min.val
                root.right = self.deleteNode(root.right,min.val)
        
        return root