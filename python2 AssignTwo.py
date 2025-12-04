'''
Removing a Node from a Singly Linked List
====================================
Task: Implement a method remove(data) in the LinkedList class that removes the first occurrence of a node
 with the specified data from the list.
'''

#create a class for node
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# create a class for the linkedList
class LinkedList:
    def __init__(self):# reference the head first
        self.head = None

 #need to add numbers to the linkedlist by append data
    def append(self, data):
        new_node = Node(data)  #create a new variable for node class that wll have data
        if not self.head:
            self.head = new_node  #if the head is empty then get new node
            return
        last = self.head #last digit in list or only digit then reference it to be the head
        while last.next:
            last = last.next  # while there is a pointer to the head continue and store here
        last.next = new_node   # while nothing assign to here

    def remove(self, data):
        current =  self.head
        previous = None

        if current and current.data == data:
            self.head = current.next # moves data to the next node
            current = None    # frees the data
            return

        while current and current.data != data:
            previous = current
            current = current.next

        if not current:
            print("Node is not found in the LinkedList! ")
            return

        previous.next = current.next
        current = None

    def print_list(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

linkedlist = LinkedList()
linkedlist.append(10)
linkedlist.append(20)
linkedlist.append(30)
linkedlist.append(40)
linkedlist.append(50)

linkedlist.print_list()

linkedlist.remove(40)
linkedlist.print_list()