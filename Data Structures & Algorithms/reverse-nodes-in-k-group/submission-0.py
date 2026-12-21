# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        
        pre_head = None
        pre_tail = None
        new_head = None
        node = head

        while node:
            next_node = node
            n = k

            while n > 0 and next_node:
                next_node = next_node.next
                n -= 1
            if n > 0:
                pre_tail.next = node
                break
            
            n = k
            pre = None
            cur = node
            cur_tail = None
            while n > 0 and cur:
                if n == k:
                    cur_tail = cur
                temp = cur.next
                cur.next = pre
                pre = cur
                cur = temp
                n -= 1
            node = cur
            if not new_head:
                new_head = pre
            if pre_tail:
                pre_tail.next = pre
            pre_tail = cur_tail

        return new_head
            
            
                

