# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dic = {}
        cur = head
        i = 0
        while cur:
            dic[cur] = i
            i += 1
            cur = cur.next
        b = a = None
        l = len(dic)

        for k, v in dic.items():
            if v == l - n -1:
                b = k
            elif v == l - n + 1:
                a = k
        if n != l:
            b.next = a
        if n == l:
            return head.next
        return head