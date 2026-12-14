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
        #we found node to delete
        else:
            # With no left child, the right child takes its place.
            if not root.left:
                return root.right

            # With no right child, the left child takes its place.
            elif not root.right:
                return root.left
         
            else:
                # With two children, find the smallest node in the right subtree.
                # This is the inorder successor and can replace the deleted value.
                min = self.findMinNode(root.right)
                root.val = min.val

                # Remove the successor from the right subtree so it isn't duplicated.
                root.right = self.deleteNode(root.right,min.val)
        
        return root