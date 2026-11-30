
class Solution:
    def sortedArrayToBST(self, nums):
        def createTree(left, right):
            if left > right:
                return None

            mid = (left + right) // 2

            root = TreeNode(nums[mid])

            root.left = createTree(left, mid - 1)
            root.right = createTree(mid + 1, right)

            return root

        return createTree(0, len(nums) - 1)
