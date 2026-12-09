# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not root and subRoot:
            return False
        if root and not subRoot:
            return False

        def checkTree(root, subroot):
            if not root and not subroot:
                return True
            if root and not subroot:
                return False
            if not root and subroot:
                return False
            if root.val != subroot.val:
                return False
            return checkTree(root.left, subroot.left) and checkTree(root.right, subroot.right)


        if checkTree(root, subRoot):
            print(root.val, subRoot.val)
            return True
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot) 

        # 1
    #   2   3
#     4  5    
#    6
