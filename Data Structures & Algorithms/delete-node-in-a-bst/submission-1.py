class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def findMinNode(self, root):
        """
        Find the node with the smallest value in a BST subtree.

        The smallest value is always found by repeatedly
        following left children.
        """
        curr = root

        while curr and curr.left:
            curr = curr.left

        return curr

    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        # If the tree/subtree is empty, the key was not found.
        if not root:
            return None

        # The key is larger, so search in the right subtree.
        if key > root.val:
            root.right = self.deleteNode(root.right, key)

        # The key is smaller, so search in the left subtree.
        elif key < root.val:
            root.left = self.deleteNode(root.left, key)

        # root.val == key, so this is the node we need to delete.
        else:
            # Case 1: The node has no left child.
            # Replace it with its right subtree.
            if not root.left:
                return root.right

            # Case 2: The node has no right child.
            # Replace it with its left subtree.
            elif not root.right:
                return root.left  

            # Case 3: The node has two children.
            else:
                # Find the smallest node in the right subtree.
                # This is the node's inorder successor.
                successor = self.findMinNode(root.right)

                # Copy the successor's value into the current node.
                root.val = successor.val

                # Delete the duplicate successor node from the right subtree.
                root.right = self.deleteNode(root.right, successor.val)

        # Return the (possibly updated) root of this subtree.
        return root