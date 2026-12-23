"""
Input: 1 → 3 → 5 → 2
Output: 3 → 5
"""


class Node:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


def removeHeadAndTail(head):
    if not head:
        return None

    if not head.next or not head.next.next:
        return None

    else:
        head = head.next
        curr = head

        while curr.next.next:
            curr = curr.next

        curr.next = None

    return head


def buildLL(head):
    res = ""

    while head:
        res += str(head.val) + "->"
        head = head.next

    return res[:-2]


# Input: 1 → 3 → 5 → 2
# Output: 3 → 5

head = Node(1, Node(3, Node(5, Node(2))))
print(buildLL(removeHeadAndTail(head)))
Tc: O(n)
Sc: O(n)

"""
Problem Prompt
Given a singly linked list and an integer k (where k >= 2), remove every kth node from the list and return the head of the modified linked list.
Nodes are counted starting from position 1. So for k = 2, you would remove the 2nd, 4th, 6th nodes, and so on.
Example(s)
Example 1:
Input: 1 → 3 → 6 → 2, k = 2
Output: 1 → 6
Explanation: Nodes at positions 2 (value 3) and 4 (value 2) are removed.

dummy = Node(0, head)
prev_node = dummy 
curr = head 
i = 1

loop through the list 
  if k // i == 0:
    prev_node = curr.next 
    prev_node = curr 

    curr = curr.next 
return dummy 

"""


def removeKthNode(head, k):
    dummy = Node(0, head)
    prev_node = dummy
    curr = head
    i = 1

    while curr:
        if i % k == 0:
            prev_node.next = curr.next
        else:
            prev_node = curr
        i += 1
        curr = curr.next
    return dummy.next


# Input: 1 → 3 → 6 → 2, k = 2

# Output: 1 → 6

head = Node(1, Node(3, Node(6, Node(2))))
k = 2
print(buildLL(removeKthNode(head, k)))

"""
Problem Prompt
Given a singly linked list and a sorted array of integers representing indices (0-indexed), remove all nodes at the positions specified by the indices array and return the modified list's head.
The indices array is guaranteed to be sorted in ascending order and contains no duplicates. All indices in the array are valid positions within the linked list.
Example(s)
Input: list: 1 → 3 → 5 → 2, indices: [0, 2]
Output: 3 → 2
Explanation: Remove nodes at index 0 (value 1) and index 2 (value 5)

approach:
dummy node 
prev_node 
curr
i = 0 

loop through the list 
    if i in indices:
        prev_node.next = curr.next 
    else:
        prev_node = curr 
    i += 1 
    curr = curr.next 
return dummy 
"""


def removeKIndicesNode(head, indices):
    dummy = Node(0, head)
    prev_node = dummy
    curr = head

    i = 0
    while curr:
        if i in indices:
            prev_node.next = curr.next
        else:
            prev_node = curr
        i += 1

        curr = curr.next

    return dummy.next


# Input: list: 1 → 3 → 5 → 2
# indices: [0, 2]

head = Node(1, Node(3, Node(5, Node(2))))
indices = [0, 2]

print(buildLL(removeKIndicesNode(head, indices)))

# Input: list: 5 → 10 → 15 → 20, indices: [1, 3]
# Output: 5 → 15

head = Node(5, Node(10, Node(15, Node(20))))
indices = [1, 3]

print(buildLL(removeKIndicesNode(head, indices)))
