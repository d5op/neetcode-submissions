# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        dic = {}
        for l in lists:
            while l:
                dic[l] = l.val
                l = l.next
        pre = h = ListNode()
        for k, v in sorted(dic.items(), key=lambda x: x[1]):
           pre.next = k
           pre = k
        pre.next = None
        return h.next
