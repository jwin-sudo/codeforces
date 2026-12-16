'''
## Maximum Level Sum

Given the root of a binary tree, return the largest sum among all levels of the tree. A level is all nodes at 
the same depth from the root: the root is at level 0, its children are at level 1, and so on. Each node 
contains an integer value, which may be positive, negative, or zero.

#### Examples

**Example 1**

```
Input:
        1
      /   \
     2     12
    / \   /  \
   3   4 0    3

Output: 14
```

Explanation:

-   Level 0 sum = 1
-   Level 1 sum = 2 + 12 = 14
-   Level 2 sum = 3 + 4 + 0 + 3 = 10

The maximum level sum is 14.

**Example 2**

```
Input:
      5
     / \
  -10   3

Output: 5
```

Explanation:

-   Level 0 sum = 5
-   Level 1 sum = -10 + 3 = -7

The maximum level sum is 5.

#### Signature

maxLevelSum(root: TreeNode?) -> Integer

EXPLORE

- If tree is empty -> return 0

BRAINSTORM

BFS: Level order traversal

Queue element: Tuple of node value and level

1. BFS traverse each level
2. For each level, track current level, and current sum
3. If current sum is greater than max sum replace it
4. Return max sum of a level
'''

from __future__ import annotations

from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "TreeNode | None" = None, right: "TreeNode | None" = None):
        self.val = val
        self.left = left
        self.right = right


def build_tree(values: List[Optional[int]]) -> Optional[TreeNode]:
    """
    Build a binary tree from a level-order list. None marks an empty slot.
    A missing node contributes no child slots (LeetCode-style), e.g.
      [1, 2, 3, None, 4]  ->     1
                                / \\
                               2   3
                                \\
                                 4
    """
    if not values or values[0] is None:
        return None

    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()

        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1

        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


def print_tree(root: Optional[TreeNode]) -> None:
    """Print the tree vertically, using / and \\ to connect parents to children."""
    if root is None:
        print("(empty tree)")
        return

    def height(n):
        return 0 if n is None else 1 + max(height(n.left), height(n.right))

    def max_label(n):
        if n is None:
            return 0
        return max(len(str(n.val)), max_label(n.left), max_label(n.right))

    H = height(root)
    L = max_label(root)

    # offset[d]: horizontal distance from a depth-d node to its children.
    # half[d]: half-width of a full subtree rooted at depth d.
    offset = [0] * H
    half = [0] * (H + 1)
    for d in range(H - 2, -1, -1):
        offset[d] = max(2, half[d + 1] + (L + 2) // 2)
        half[d] = offset[d] + half[d + 1]

    grid = {}  # (row, col) -> char

    def put(row, col, text):
        for j, ch in enumerate(text):
            grid[(row, col + j)] = ch

    def place(node, depth, row, col):
        s = str(node.val)
        put(row, col - (len(s) - 1) // 2, s)
        o = offset[depth] if depth < H - 1 else 0
        for child, sign, slash in ((node.left, -1, "/"), (node.right, 1, "\\")):
            if child is None:
                continue
            for i in range(1, o):
                grid[(row + i, col + sign * i)] = slash
            place(child, depth + 1, row + o, col + sign * o)

    place(root, 0, 0, half[0])

    min_col = min(c for _, c in grid)
    max_col = max(c for _, c in grid)
    max_row = max(r for r, _ in grid)
    for r in range(max_row + 1):
        line = "".join(grid.get((r, c), " ") for c in range(min_col, max_col + 1))
        print(line.rstrip())


    

from collections import deque
def maxLevelSum(root) -> int:
    level = 1
    best_level = 1
    queue = deque([root])
    maxSum = 0 

    while queue:
        current_sum = 0

        for _ in range(len(queue)):
            node = queue.popleft()
            current_sum += node.val

            if node.left:
                queue.append(node.left)
        
            if node.right:
                queue.append(node.right)
        
        if current_sum > maxSum:
            maxSum = current_sum
            best_level = level 

        level += 1

    return best_level
    

root = TreeNode(1, TreeNode(2, TreeNode(3), TreeNode(4)), TreeNode(12, TreeNode(0), TreeNode(3)))   

print(maxLevelSum(root)) #14
            
