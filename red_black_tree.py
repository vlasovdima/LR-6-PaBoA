"""
Red-Black Tree Implementation in Python
Includes: insert, delete, search operations with automatic balancing

Properties of Red-Black Tree:
1. Every node is either red or black
2. Root is black
3. All leaves (NIL) are black
4. If a node is red, both its children are black (no two consecutive red nodes)
5. Every path from a node to its descendant leaves contains the same number of black nodes
"""


class Color:
    """Enum for node colors"""
    RED = True
    BLACK = False


class RBNode:
    """Node class for Red-Black Tree"""
    
    def __init__(self, key):
        self.key = key
        self.color = Color.RED  # New nodes are always red initially
        self.left = None
        self.right = None
        self.parent = None


class RedBlackTree:
    """Red-Black Tree implementation with insert, delete, and search operations"""
    
    def __init__(self):
        self.NIL = RBNode(None)  # Sentinel node
        self.NIL.color = Color.BLACK
        self.root = self.NIL
    
    def is_red(self, node):
        """Check if a node is red"""
        return node is not None and node.color == Color.RED
    
    def is_black(self, node):
        """Check if a node is black"""
        return node is None or node == self.NIL or node.color == Color.BLACK
    
    def rotate_left(self, x):
        """Perform left rotation around node x"""
        y = x.right
        x.right = y.left
        
        if y.left != self.NIL:
            y.left.parent = x
        
        y.parent = x.parent
        
        if x.parent is None:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y
        
        y.left = x
        x.parent = y
    
    def rotate_right(self, y):
        """Perform right rotation around node y"""
        x = y.left
        y.left = x.right
        
        if x.right != self.NIL:
            x.right.parent = y
        
        x.parent = y.parent
        
        if y.parent is None:
            self.root = x
        elif y == y.parent.left:
            y.parent.left = x
        else:
            y.parent.right = x
        
        x.right = y
        y.parent = x
    
    def insert(self, key):
        """Insert a key into the Red-Black tree"""
        new_node = RBNode(key)
        new_node.left = self.NIL
        new_node.right = self.NIL
        
        parent = None
        current = self.root
        
        # Find insertion position
        while current != self.NIL:
            parent = current
            if new_node.key < current.key:
                current = current.left
            elif new_node.key > current.key:
                current = current.right
            else:
                # Duplicate keys are not allowed
                return
        
        new_node.parent = parent
        
        if parent is None:
            self.root = new_node
            new_node.color = Color.BLACK
            return
        
        if new_node.key < parent.key:
            parent.left = new_node
        else:
            parent.right = new_node
        
        # Fix Red-Black properties
        self._fix_insert(new_node)
    
    def _fix_insert(self, k):
        """Fix Red-Black properties after insertion"""
        while k.parent and k.parent.color == Color.RED:
            if k.parent == k.parent.parent.left:
                uncle = k.parent.parent.right
                
                if uncle.color == Color.RED:
                    # Case 1: Uncle is red
                    uncle.color = Color.BLACK
                    k.parent.color = Color.BLACK
                    k.parent.parent.color = Color.RED
                    k = k.parent.parent
                else:
                    if k == k.parent.right:
                        # Case 2: Uncle is black, node is right child
                        k = k.parent
                        self.rotate_left(k)
                    
                    # Case 3: Uncle is black, node is left child
                    k.parent.color = Color.BLACK
                    k.parent.parent.color = Color.RED
                    self.rotate_right(k.parent.parent)
            else:
                uncle = k.parent.parent.left
                
                if uncle.color == Color.RED:
                    # Case 1: Uncle is red
                    uncle.color = Color.BLACK
                    k.parent.color = Color.BLACK
                    k.parent.parent.color = Color.RED
                    k = k.parent.parent
                else:
                    if k == k.parent.left:
                        # Case 2: Uncle is black, node is left child
                        k = k.parent
                        self.rotate_right(k)
                    
                    # Case 3: Uncle is black, node is right child
                    k.parent.color = Color.BLACK
                    k.parent.parent.color = Color.RED
                    self.rotate_left(k.parent.parent)
        
        self.root.color = Color.BLACK
    
    def delete(self, key):
        """Delete a key from the Red-Black tree"""
        self._delete_node(self.root, key)
    
    def _delete_node(self, node, key):
        """Find and delete a node with the given key"""
        z = self.NIL
        
        # Find the node to delete
        current = node
        while current != self.NIL:
            if current.key == key:
                z = current
            
            if current.key <= key:
                current = current.right
            else:
                current = current.left
        
        if z == self.NIL:
            print(f"Key {key} not found in the tree")
            return
        
        self._rb_delete(z)
    
    def _rb_delete(self, z):
        """Delete node z and fix Red-Black properties"""
        y = z
        y_original_color = y.color
        
        if z.left == self.NIL:
            x = z.right
            self._transplant(z, z.right)
        elif z.right == self.NIL:
            x = z.left
            self._transplant(z, z.left)
        else:
            y = self._minimum(z.right)
            y_original_color = y.color
            x = y.right
            
            if y.parent == z:
                x.parent = y
            else:
                self._transplant(y, y.right)
                y.right = z.right
                y.right.parent = y
            
            self._transplant(z, y)
            y.left = z.left
            y.left.parent = y
            y.color = z.color
        
        if y_original_color == Color.BLACK:
            self._fix_delete(x)
    
    def _transplant(self, u, v):
        """Replace subtree rooted at u with subtree rooted at v"""
        if u.parent is None:
            self.root = v
        elif u == u.parent.left:
            u.parent.left = v
        else:
            u.parent.right = v
        
        v.parent = u.parent
    
    def _minimum(self, node):
        """Get the node with minimum key value in a subtree"""
        current = node
        while current.left != self.NIL:
            current = current.left
        return current
    
    def _fix_delete(self, x):
        """Fix Red-Black properties after deletion"""
        while x != self.root and x.color == Color.BLACK:
            if x == x.parent.left:
                s = x.parent.right
                
                if s.color == Color.RED:
                    # Case 1: Sibling is red
                    s.color = Color.BLACK
                    x.parent.color = Color.RED
                    self.rotate_left(x.parent)
                    s = x.parent.right
                
                if s.left.color == Color.BLACK and s.right.color == Color.BLACK:
                    # Case 2: Both children of sibling are black
                    s.color = Color.RED
                    x = x.parent
                else:
                    if s.right.color == Color.BLACK:
                        # Case 3: Right child of sibling is black
                        s.left.color = Color.BLACK
                        s.color = Color.RED
                        self.rotate_right(s)
                        s = x.parent.right
                    
                    # Case 4: Right child of sibling is red
                    s.color = x.parent.color
                    x.parent.color = Color.BLACK
                    s.right.color = Color.BLACK
                    self.rotate_left(x.parent)
                    x = self.root
            else:
                s = x.parent.left
                
                if s.color == Color.RED:
                    # Case 1: Sibling is red
                    s.color = Color.BLACK
                    x.parent.color = Color.RED
                    self.rotate_right(x.parent)
                    s = x.parent.left
                
                if s.left.color == Color.BLACK and s.right.color == Color.BLACK:
                    # Case 2: Both children of sibling are black
                    s.color = Color.RED
                    x = x.parent
                else:
                    if s.left.color == Color.BLACK:
                        # Case 3: Left child of sibling is black
                        s.right.color = Color.BLACK
                        s.color = Color.RED
                        self.rotate_left(s)
                        s = x.parent.left
                    
                    # Case 4: Left child of sibling is red
                    s.color = x.parent.color
                    x.parent.color = Color.BLACK
                    s.left.color = Color.BLACK
                    self.rotate_right(x.parent)
                    x = self.root
        
        x.color = Color.BLACK
    
    def search(self, key):
        """Search for a key in the Red-Black tree"""
        current = self.root
        
        while current != self.NIL:
            if key == current.key:
                return current
            elif key < current.key:
                current = current.left
            else:
                current = current.right
        
        return None
    
    def inorder_traversal(self):
        """Return inorder traversal of the tree"""
        result = []
        self._inorder_recursive(self.root, result)
        return result
    
    def _inorder_recursive(self, node, result):
        """Recursive helper for inorder traversal"""
        if node is not None and node != self.NIL:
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
        if node is not None and node != self.NIL:
            result.append(node.key)
            self._preorder_recursive(node.left, result)
            self._preorder_recursive(node.right, result)
    
    def check_properties(self):
        """Check if all Red-Black tree properties are satisfied"""
        # Property 2: Root is black
        if self.root.color != Color.BLACK:
            return False
        
        # Properties 4 and 5: Check recursively
        black_count = self._check_properties_helper(self.root)
        return black_count is not None
    
    def _check_properties_helper(self, node):
        """Helper to check Red-Black properties"""
        if node is None or node == self.NIL:
            return 1
        
        # Property 4: No two consecutive red nodes
        if node.color == Color.RED:
            if (node.left is not None and node.left.color == Color.RED) or \
               (node.right is not None and node.right.color == Color.RED):
                return None
        
        # Property 5: Same black height on all paths
        left_black_height = self._check_properties_helper(node.left)
        right_black_height = self._check_properties_helper(node.right)
        
        if left_black_height is None or right_black_height is None:
            return None
        
        if left_black_height != right_black_height:
            return None
        
        if node.color == Color.BLACK:
            return left_black_height + 1
        else:
            return left_black_height
    
    def get_tree_height(self):
        """Get the height of the entire tree"""
        return self._get_height(self.root)
    
    def _get_height(self, node):
        """Get the height of a subtree"""
        if node is None or node == self.NIL:
            return 0
        return 1 + max(self._get_height(node.left), self._get_height(node.right))


def test_red_black_tree():
    """Test function for Red-Black Tree"""
    print("=" * 50)
    print("Red-Black Tree Test")
    print("=" * 50)
    
    rb = RedBlackTree()
    
    # Insert elements
    print("\nInserting elements: 10, 20, 30, 40, 50, 25")
    for key in [10, 20, 30, 40, 50, 25]:
        rb.insert(key)
        print(f"  Inserted {key}, Valid: {rb.check_properties()}, Height: {rb.get_tree_height()}")
    
    print(f"\nInorder traversal: {rb.inorder_traversal()}")
    print(f"Preorder traversal: {rb.preorder_traversal()}")
    
    # Search test
    print("\nSearch tests:")
    for key in [25, 100]:
        result = rb.search(key)
        print(f"  Search {key}: {'Found' if result else 'Not found'}")
    
    # Delete test
    print("\nDeleting element 30")
    rb.delete(30)
    print(f"  After deletion - Valid: {rb.check_properties()}, Height: {rb.get_tree_height()}")
    print(f"  Inorder traversal: {rb.inorder_traversal()}")
    
    print("\n" + "=" * 50)


if __name__ == "__main__":
    test_red_black_tree()
