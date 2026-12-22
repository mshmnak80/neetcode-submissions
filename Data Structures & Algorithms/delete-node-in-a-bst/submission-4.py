# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        
        if not root:
            return None
        
        # find the node to delete
        if key < root.val:
            root.left = self.deleteNode(root.left,key)
        elif key > root.val:
            root.right = self.deleteNode(root.right,key)

        # found the node to delete
        # if it is a leaf node bith right and left are none so any conditon from below will rettrn None to parent
        #case 1 it has 1 leaf node
        else:

            if not root.left:
                return root.right # parent of deleted node will point to the root.left of node being deleted
            elif not root.right:
                return root.left
            else:

                curr = root.right
                while curr and curr.left:
                    curr = curr.left 
                
                root.val = curr.val

                root.right = self.deleteNode(root.right,curr.val)
        return root