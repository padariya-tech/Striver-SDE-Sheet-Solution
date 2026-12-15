class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:

    # preorder: [ root | left subtree | right subtree ]
    # inorder:  [ left subtree | root | right subtree ]
    # TC: O(n)  SC: O(n) map + O(h) recursion stack
    def build(self,prestart,preend,instart,inend,in_map):

        # empty range -> no node
        if prestart > preend or instart > inend:
            return None

        # first element of preorder range is the root
        pre_element = self.preorder[prestart]
        node = TreeNode(pre_element)

        # root position in inorder splits left and right subtree
        find_in_map = in_map[pre_element]

        # number of nodes in left subtree
        leftElement = find_in_map - instart

        # left subtree: preorder starts right AFTER root (prestart + 1)
        node.left = self.build(prestart+1,prestart+leftElement,instart,find_in_map-1,in_map)
        node.right = self.build(prestart+leftElement+1,preend,find_in_map+1,inend,in_map)

        return node

    def ConstructTree(self,inorder,preorder):

        self.preorder = preorder

        in_map = {}
        for i in range(len(inorder)):
            in_map[inorder[i]]=i

        prestart = 0
        preend = len(preorder) - 1
        instart = 0
        inend = len(inorder) - 1
        root = self.build(prestart,preend,instart,inend,in_map)

        return root


def printPreorder(root, res):
    if root is None:
        return
    res.append(root.val)
    printPreorder(root.left, res)
    printPreorder(root.right, res)


def printInorder(root, res):
    if root is None:
        return
    printInorder(root.left, res)
    res.append(root.val)
    printInorder(root.right, res)


if __name__== "__main__":

    #         3
    #        / \
    #       9   20
    #          /  \
    #         15   7
    preorder = [3,9,20,15,7]
    inorder = [9,3,15,20,7]

    sol = Solution()
    root = sol.ConstructTree(inorder,preorder)

    pre, ino = [], []
    printPreorder(root, pre)
    printInorder(root, ino)
    print("Preorder:", pre)
    print("Inorder: ", ino)
