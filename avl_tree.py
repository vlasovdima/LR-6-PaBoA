"""
AVL Tree Implementation in Python
Includes: insert, delete, search operations with automatic balancing
"""


class AVLNode:
    """Node class for AVL Tree"""
    
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:
    """AVL Tree implementation with insert, delete, and search operations"""
    
    def __init__(self):
        self.root = None
    
    def get_height(self, node):
        """Get the height of a node"""
        if node is None:
            return 0
        return node.height
    
    def get_balance(self, node):
        """Get the balance factor of a node"""
        if node is None:
            return 0
        return self.get_height(node.left) - self.get_height(node.right)
    
    def update_height(self, node):
        """Update the height of a node"""
        if node is not None:
            node.height = 1 + max(self.get_height(node.left), self.get_height(node.right))
    
    def rotate_right(self, y):
        """Perform right rotation around node y"""
        x = y.left
        T2 = x.right
        
        # Perform rotation
        x.right = y
        y.left = T2
        
        # Update heights
        self.update_height(y)
        self.update_height(x)
        
        return x
    
    def rotate_left(self, x):
        """Perform left rotation around node x"""
        y = x.right
        T2 = y.left
        
        # Perform rotation
        y.left = x
        x.right = T2
        
        # Update heights
        self.update_height(x)
        self.update_height(y)
        
        return y
    
    def balance_node(self, node):
        """Balance a node based on its balance factor"""
        if node is None:
            return None
        
        self.update_height(node)
        balance = self.get_balance(node)
        
        # Left Heavy
        if balance > 1:
            # Left-Right case
            if self.get_balance(node.left) < 0:
                node.left = self.rotate_left(node.left)
            # Left-Left case
            return self.rotate_right(node)
        
        # Right Heavy
        if balance < -1:
            # Right-Left case
            if self.get_balance(node.right) > 0:
                node.right = self.rotate_right(node.right)
            # Right-Right case
            return self.rotate_left(node)
        
        return node
    
    def insert(self, key):
        """Insert a key into the AVL tree"""
        self.root = self._insert_recursive(self.root, key)
    
    def _insert_recursive(self, node, key):
        """Recursive helper method for insertion"""
        # Standard BST insertion
        if node is None:
            return AVLNode(key)
        
        if key < node.key:
            node.left = self._insert_recursive(node.left, key)
        elif key > node.key:
            node.right = self._insert_recursive(node.right, key)
        else:
            # Duplicate keys are not allowed
            return node
        
        return self.balance_node(node)
    
    def delete(self, key):
        """Delete a key from the AVL tree"""
        self.root = self._delete_recursive(self.root, key)
    
    def _delete_recursive(self, node, key):
        """Recursive helper method for deletion"""
        # Standard BST deletion
        if node is None:
            return node
        
        if key < node.key:
            node.left = self._delete_recursive(node.left, key)
        elif key > node.key:
            node.right = self._delete_recursive(node.right, key)
        else:
            # Node with only one child or no child
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            
            # Node with two children: Get inorder successor
            temp = self._get_min_value_node(node.right)
            node.key = temp.key
            node.right = self._delete_recursive(node.right, temp.key)
        
        return self.balance_node(node)
    
    def _get_min_value_node(self, node):
        """Get the node with minimum key value in a subtree"""
        current = node
        while current.left is not None:
            current = current.left
        return current
    
    def search(self, key):
        """Search for a key in the AVL tree"""
        return self._search_recursive(self.root, key)
    
    def _search_recursive(self, node, key):
        """Recursive helper method for search"""
        if node is None or node.key == key:
            return node
        
        if key < node.key:
            return self._search_recursive(node.left, key)
        return self._search_recursive(node.right, key)
    
    def inorder_traversal(self):
        """Return inorder traversal of the tree"""
        result = []
        self._inorder_recursive(self.root, result)
        return result
    
    def _inorder_recursive(self, node, result):
        """Recursive helper for inorder traversal"""
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append(node.key)
            self._inorder_recursive(node.right, result)
    
    def preorder_traversal(self):
        """Return preorder traversal of the tree"""
        result = []
        self._preorder_recursive(self.root, result)
        return result
    
    def _preorder_recursive(self, node, result):
        """Recursive helper for preorder traversal"""
        if node is not None:
            result.append(node.key)
            self._preorder_recursive(node.left, result)
            self._preorder_recursive(node.right, result)
    
    def is_balanced(self):
        """Check if the tree is balanced (AVL property)"""
        return self._check_balanced(self.root)
    
    def _check_balanced(self, node):
        """Recursive helper to check balance"""
        if node is None:
            return True
        
        balance = self.get_balance(node)
        if abs(balance) > 1:
            return False
        
        return self._check_balanced(node.left) and self._check_balanced(node.right)
    
    def get_tree_height(self):
        """Get the height of the entire tree"""
        return self.get_height(self.root)


def test_avl_tree():
    """Test function for AVL Tree"""
    print("=" * 50)
    print("AVL Tree Test")
    print("=" * 50)
    
    avl = AVLTree()
    
    # Insert elements
    print("\nInserting elements: 10, 20, 30, 40, 50, 25")
    for key in [10, 20, 30, 40, 50, 25]:
        avl.insert(key)
        print(f"  Inserted {key}, Balanced: {avl.is_balanced()}, Height: {avl.get_tree_height()}")
    
    print(f"\nInorder traversal: {avl.inorder_traversal()}")
    print(f"Preorder traversal: {avl.preorder_traversal()}")
    
    # Search test
    print("\nSearch tests:")
    for key in [25, 100]:
        result = avl.search(key)
        print(f"  Search {key}: {'Found' if result else 'Not found'}")
    
    # Delete test
    print("\nDeleting element 30")
    avl.delete(30)
    print(f"  After deletion - Balanced: {avl.is_balanced()}, Height: {avl.get_tree_height()}")
    print(f"  Inorder traversal: {avl.inorder_traversal()}")
    
    print("\n" + "=" * 50)


if __name__ == "__main__":
    test_avl_tree()
