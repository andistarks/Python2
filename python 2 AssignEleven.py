

'''
Implement a binary search tree (BST) and include methods for inserting nodes and searching for a value.
Instructions:
Implement a class Node that represents a node in the BST.
Implement a class BinarySearchTree that supports inserting nodes and searching for a value.
Write test cases to verify the implementation.
'''


class Node:
    def __init__(self,key):
        self.key = key  # we will use it to store the value of the node
        self.left = None
        self.right = None  # these are my pointers


class BinarySearchTree:
    def __init__(self):
        self.root = None #root node is starting with nothing

       #this function will allow us to insert a new key in to the BST
    def insert(self, key):
        #check if the tree is empty, then create the root node if it is
        if self.root is None:
            self.root = Node(key)

        else:
            self.insert_recursive(self.root, key)

    def insert_recursive(self, current, key):
        if key < current.key:

            if current.left is None: # if the key is smaller, then it should go to the left
                current.left = Node(key)

            else:
                self.insert_recursive(current.left, key) #

        elif key > current.key:
            if current.right is None: # if the key is bigger, then it should go to the right
                current.right = Node(key)
            else:
                self.insert_recursive(current.right, key)

    def search(self, key):
       return self.search_recursive(self.root, key)

    def search_recursive(self, current, key):
        if current is None:
            return False

        if key == current.key:
            return True

        elif key < current.key:
            return self.search_recursive(current.left, key)
        else:
            return self.search_recursive(current.right, key)


def test():
    bst = BinarySearchTree()
    list_values = [50, 30, 70, 20,40,60, 80]

    for i in list_values:
        bst.insert(i)

    assert bst.search(70) == True
    assert bst.search(35) == False

    print("All tests passed")

test()