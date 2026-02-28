import random


class BinarySearch:
    def __init__(self):
        self.root = None

    def insert(self, key):
        self.root = self.insert2(self.root, key)

    def insert2(self, root, key):
        if root is None:
            return Node(key)
        if key < root.key:
            root.left = self.insert2(root.left, key)
        else:
            root.right = self.insert2(root.right, key)
        return root

    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(root.key, end=" ")
            self.inorder(root.right)

class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
def Master():
    bst = BinarySearch
()
    for _ in range(20):
        bst.insert(random.randint(0, 100))
    bst.inorder(bst.root)

if __name__ == "__Master__":
    Master()