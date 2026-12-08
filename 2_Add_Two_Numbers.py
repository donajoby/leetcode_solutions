LEETCODE SOLUTIONS
1. class Solution:
    def addTwoNumbers(self, l1, l2):

        dummy = ListNode(0)
        temp = dummy
        carry = 0

        while l1 or l2 or carry:

            x = l1.val if l1 else 0
            y = l2.val if l2 else 0

            total = x + y + carry

            carry = total // 10
            digit = total % 10

            temp.next = ListNode(digit)
            temp = temp.next

            if l1:
                l1 = l1.next

            if l2:
                l2 = l2.next

        return dummy.nextx`

Data Structure Linked List
1. Create a dummy node: dummy = ListNode(0) to start the output linked list.
2. Create temp pointer: temp = dummy to track the last node in the output list.
3. Initialize carry: carry = 0 to store overflow from addition.
4. Loop: while l1 or l2 or carry – continue while either input list has nodes or carry remains.
5. Get values: Extract current node values from l1 and l2. If a list ends, use 0.
6. Add values: total = x + y + carry.
7. Calculate digit and carry:
   - digit = total % 10
   - carry = total // 10
8. Create output node: temp.next = ListNode(digit).
9. Move pointers: Move temp, l1 and l2 to their next nodes.
10. Return: return dummy.next to get the result without the dummy node.