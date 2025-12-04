


#create a class
class Queue:
    def __init__(self):
        self.queue = []

    def enqueue(self, item):
        self.queue.append(item) #this is how to add an item to the queue

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Dequeue from empty queue")
        return self.queue.pop(0) # if something is thee we remove the item from the queue = pop

    def is_empty(self):
        return len(self.queue) == 0

    def size(self):
        return len(self.queue)


queue = Queue()  # store class inside variable

queue.enqueue(10)
queue.enqueue(20)
queue.enqueue(30)

print("Dequeue item: ", queue.dequeue())
print("Size of the queue is: ", queue.size())

print("Is the queue empty?  ", queue.is_empty())














'''
Implement a class      Queue with the following methods:
enqueue(item): Adds an item to the end of the queue.
dequeue(): Removes and returns the item at the front of the queue. If the queue is empty, it should raise an exception.
is_empty(): Returns True if the queue is empty, False otherwise.
size(): Returns the number of items in the queue.
Write a few test cases to demonstrate the functionality of the queue.
'''