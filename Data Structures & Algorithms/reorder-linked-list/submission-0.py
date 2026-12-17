# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        #find the middle
        #split the sides and reverse the 2nd half
        #merge the two lists

        s, f = head, head.next

        while f and f.next:
            s = s.next
            f = f.next.next

        second = s.next #head of new list
        prev = s.next = None #to split the two lists

        while second:
            next_node = second.next
            second.next = prev
            prev = second
            second = next_node

        
        #merge    
        first, second = head, prev

        while second:
            tmp1, tmp2 = first.next, second.next
            first.next = second
            second.next = tmp1
            first, second = tmp1, tmp2

            


