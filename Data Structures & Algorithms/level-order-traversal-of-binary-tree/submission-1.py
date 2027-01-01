# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        de = deque([root])
        res = []
        if not root: return []
        while de:
            l = []
            for _ in range(len(de)):
                pop = de.popleft()
                l.append(pop.val)
                if pop.left:
                    de.append(pop.left)
                if pop.right:
                    de.append(pop.right)
            res.append(l)
        return res