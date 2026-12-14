# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root :
            return []
        nested_list = []
        
        q = deque()
        q.append(root)
        while len(q) > 0:
            l1 = []
            for i in range(len(q)):
                curr = q.popleft()
                
                if curr:
                    l1.append(curr.val)

                if(curr.left):
                    q.append(curr.left)
                if(curr.right):
                    q.append(curr.right)
            nested_list.append(l1)
        
        return nested_list
        

        