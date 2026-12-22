# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        lst = []
        temp = head
        #Retrive the values into an array
        while temp is not None:
            lst.append(temp.val)
            temp = temp.next
        #put the values into the linked list from right side of the array
        temp =  head

        for i in range(len(lst)-1,-1,-1):
            temp.val = lst[i]
            temp = temp.next
        
        return head