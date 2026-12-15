from typing import Optional, List


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# Morris Traversal: inorder / preorder in O(1) extra space
# Idea: from the last node of the left subtree (rightmost node),
#       make a temporary thread back to the current root,
#       so we can come back up without a stack.
#
# Case 1: no left child          -> visit cur, go right
# Case 2: thread not made yet    -> make thread, go left
# Case 3: thread already exists  -> left subtree done, remove thread, go right
#
# Inorder  visits cur when thread is REMOVED (left subtree already done)
# Preorder visits cur when thread is CREATED (before going into left subtree)
#
# TC: O(n)  each edge is walked at most ~3 times
# SC: O(1)  no stack, no recursion (tree is restored at the end)
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        inorder = []
        cur = root

        while cur is not None:
            if cur.left is None:
                inorder.append(cur.val) # left element
                cur = cur.right
            else:
                # rightmost node of left subtree
                prev = cur.left
                while prev.right and prev.right != cur:
                    prev = prev.right

                if prev.right is None:
                    prev.right = cur        # create thread
                    cur = cur.left
                else:
                    prev.right = None       # remove thread
                    inorder.append(cur.val) # root will be there
                    cur = cur.right

        return inorder

    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        preorder = []
        cur = root

        while cur is not None:
            if cur.left is None:
                preorder.append(cur.val)
                cur = cur.right
            else:
                prev = cur.left
                while prev.right and prev.right != cur:
                    prev = prev.right

                if prev.right is None:
                    prev.right = cur         # create thread
                    preorder.append(cur.val) # visit root before left subtree
                    cur = cur.left
                else:
                    prev.right = None        # remove thread
                    cur = cur.right

        return preorder


if __name__ == "__main__":

    #         1
    #        / \
    #       2   3
    #      / \
    #     4   5
    #          \
    #           6
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.left.left = TreeNode(4)
    root.left.right = TreeNode(5)
    root.left.right.right = TreeNode(6)

    sol = Solution()
    print("Inorder: ", sol.inorderTraversal(root))   # [4, 2, 5, 6, 1, 3]
    print("Preorder:", sol.preorderTraversal(root))  # [1, 2, 4, 5, 6, 3]
