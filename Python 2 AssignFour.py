'''
Use Python's collections.deque to implement a more efficient queue.
Instructions:
Implement a class DequeQueue with the following methods:
enqueue(item): Adds an item to the end of the queue.
dequeue(): Removes and returns the item at the front of the queue. If the queue is empty, it should raise an exception.
is_empty(): Returns True if the queue is empty, False otherwise.
size(): Returns the number of items in the queue.
Write a few test cases to demonstrate the functionality of the queue.

'''

from collections import deque
class DequeQueue:
    def __init__(self):
        self.queue = deque()    # holds the deque object that will store the items in the queue.

    def enqueue(self, item):  #Adds an item to the end of the queue
        self.queue.append(item)

    def dequeue(self):  #Removes and returns the item at the front of the queue.
        if self.is_empty():  # checks if empty
            raise Exception("Queue is empty!Cannot dequeue from an empty queue")
        return self.queue.popleft()

    def is_empty(self):
        return len(self.queue) == 0  #Returns True if the queue is empty, False otherwise

    def size(self):
        return len(self.queue)

# Testing queue
queue1 = DequeQueue()

print(f"Initial queue size: {queue1.size()}, empty: {queue1.is_empty()}")

queue1.enqueue("peach")
queue1.enqueue("pear")
queue1.enqueue("pineapple")

print(f"After the enqueue 'peach', 'pear' , 'pineapple': size={queue1.size()}, empty={queue1.is_empty()}")
print(f"Dequeued: {queue1.dequeue()}")

print(f"After the first dequeue : size={queue1.size()}, empty={queue1.is_empty()}")
print(f"Dequeued: {queue1.dequeue()}")

print(f"After the second dequeue : size={queue1.size()}, empty={queue1.is_empty()}")
print(f"Dequeued: {queue1.dequeue()}")

print(f"After the third dequeue : size={queue1.size()}, empty={queue1.is_empty()}")
print(f"Dequeued: {queue1.dequeue()}")



