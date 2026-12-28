# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def nextLargerNodes(self, head: ListNode | None) -> list[int]:
        stack = []
        output = []
        count = 0
        while head:
            output.append(0)
            if not stack:
                stack.append([head.val, count])
            else:
                while stack and stack[-1][0] < head.val:
                    value = stack.pop()
                    output[value[1]] = head.val
                stack.append([head.val, count])
            count += 1
            head = head.next
        return output

                

        