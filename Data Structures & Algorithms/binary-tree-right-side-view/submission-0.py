# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        
        if not root:
            return []

        q = deque()

        r_list = []

        q.append(root)

        while len(q) > 0:
            qlen = len(q)
            for i in range(qlen):
                curr = q.popleft()
                # the right is added to the [1][left,right]
                #left and right will be popped from q and right will be addes
                if i == qlen - 1:
                    r_list.append(curr.val)
                if curr.left:
                    q.append(curr.left)
                if curr.right:
                    q.append(curr.right) 
                
        
        return r_list
