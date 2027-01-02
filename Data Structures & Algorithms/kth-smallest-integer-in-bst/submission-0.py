# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        cur = root
        l = 0
        while cur:
            l = cur.val
            cur = cur.right
        li = [0] * (l+1)
        def scan(root):
            if not root:
                return None
            li[root.val] = 1
            scan(root.left)
            scan(root.right)
        scan(root)
        i = 0
        for x, n in enumerate(li):
            if n == 1:
                i += 1
            if i == k:
                return x
