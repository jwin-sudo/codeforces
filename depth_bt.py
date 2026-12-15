"""
Depth of String Binary Tree
You are given a binary tree that is represented by a string. Nodes have no value. A 0 represents null and a (00) represents a node with no children, a leaf node. ((00)0) would represent a tree where the root has one left node and no right node. ((00)(00)) represents a tree with one left and one right node.

Given this representation of the tree, return the maximum depth of the tree.
Follow up (time-permitting): Can this be done with a counter instead of a stack for O(1) complexity?

Follow up (time-permitting): What if the tree might be invalid? If the tree is invalid, return -1, otherwise return the depth as before. The tree might be invalid in multiple ways. Can we handle mismatched or missing parentheses? In the original problem, we guaranteed that every node must have two children or null values. How can we handle a missing child node (or null)?

0 means there is no node(null)
(00) there is no child node(leaf node)


EXAMPLE(S)
(((00)0)0) represents this tree with a max depth of 2
    0        level0
   /       
  0          level 1
 /
0            level2

(00)
0

(  (00)  0)
    l    r
    0
  /
 0

((0(0(00)))(00)) represents this tree with a max depth of 3
    0   current open count    
   /  \ max open 
  0    0
   \
    0
      \
       0

"""

from typing import List


def depth(tree: List[str]):
    currentDepth = 0
    maxDepth = 0

    for chr in tree:
        if chr == "(":
            currentDepth += 1
            maxDepth = max(maxDepth, currentDepth)

        elif chr == ")":
            currentDepth -= 1
    if currentDepth != 0:
        return -1
    return maxDepth - 1 if maxDepth - 1 > 0 else -1


tree = "(((00)0)0)"
print(depth(tree))

tree_2 = "((0(0(00)))(00))"
print(depth(tree_2))

print(depth("") == -1)
print(depth("(00)") == 0)
print(depth("((00)(00))") == 1)
print(depth("(((00)0)0)") == 2)
print(depth("(((00)(00)0)0)") == 2)
print(depth("(((00)(00)0)(00)0)") == 2)

# malformed test cases for follow-up
print(depth("(00))") == -1)
print(depth("((00)") == -1)
print(depth(")00(") == -1)
