'''
Task: Implement a singly linked list class with the following methods:
append(data): Adds a new node with the specified data at the end of the list.
prepend(data): Adds a new node with the specified data at the beginning of the list.
print_list(): Prints all the elements in the list.
'''
# define a class named Node (initializing a node)

class Node:
    def __init__(self, data):
        self.data = data  # Assigns the given data to the node
        self.next = None  # Initialize the next attribute to null class LinkedList:


#create the linkedlist class
class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):  #Adds a new node with the specified data at the end of the list
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = new_node

    def prepend(self, data):  #Adds a new node with the specified data at the beginning of the list.
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def print_list(self):  #Prints all elements in the linked list
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")  # Indicates end of list

linkedlist = LinkedList()
linkedlist.append(10)
linkedlist.append(20)
linkedlist.append(30)
linkedlist.append(40)
linkedlist.append(50)

linkedlist.print_list()

linkedlist.prepend(25)
linkedlist.prepend(35)
linkedlist.prepend(45)
linkedlist.prepend(55)
linkedlist.print_list()