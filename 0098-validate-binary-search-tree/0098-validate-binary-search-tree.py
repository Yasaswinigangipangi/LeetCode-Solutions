class Solution:
    def isValidBST(self, root):
        def check(node, minimum, maximum):
            if node is None:
                return True

            if node.val <= minimum or node.val >= maximum:
                return False

            left = check(node.left, minimum, node.val)
            right = check(node.right, node.val, maximum)

            return left and right

        return check(root, float('-inf'), float('inf'))
