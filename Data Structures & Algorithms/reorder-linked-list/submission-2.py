# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        dic = {}
        cursor = head
        i = 0
        while cursor:
            dic[cursor] = i
            i += 1
            cursor = cursor.next 
        
        n = len(dic) 
        for k, v in dic.items():
            if v > 0 and v <= n//2:
                dic[k] = v+1
            elif v > 0 and v > n // 2:
                dic[k] = n - v
        h = cur = ListNode()

        for k, v in sorted(dic.items(), key=lambda x : x[1]):

            if v == 0:
                cur = k
            else:
                cur.next = k
                cur = cur.next
        cur.next = None



        
        