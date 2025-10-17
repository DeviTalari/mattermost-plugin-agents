class Solution:
    def transformTree(self, root):
        # Initialize sum variable
        self.sum = 0
        
        # Helper function for reverse inorder traversal
        def reverse_inorder(node):
            if not node:
                return
            # Traverse right subtree first
            reverse_inorder(node.right)
            
            # Update node's data
            temp = node.data
            node.data = self.sum
            self.sum += temp
            
            # Traverse left subtree
            reverse_inorder(node.left)
        
        # Start traversal
        reverse_inorder(root)
        return root
