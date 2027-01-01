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
        i = 0
        if not root: return []
        while de:
            for n in range(len(de)):
                pop = de.popleft()
                if i < len(res):
                    if not pop:
                        res[i].append(None)
                    else:
                        res[i].append(pop.val)
                else:
                    if not pop:
                        res.append([])
                    else:
                        res.append([pop.val])
                if pop.left:
                    de.append(pop.left)
                if pop.right:
                    de.append(pop.right)
            i += 1
        return res