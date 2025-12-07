class CircularQueue:
    """
    Implements a Circular Queue using a list and modulo arithmetic 
    for wrap-around behavior.
    """
    def __init__(self, size):
        """
        Initializes the queue with a fixed size.
        """
        self.size = size
        # The underlying storage array
        self.a = [None] * size
        # Index of the front element
        self.front = 0
        # Index of the last element
        self.rear = -1
        # Number of elements currently in the queue
        self.count = 0

    def is_empty(self):
        """
        Checks if the queue is empty.
        """
        return self.count == 0

    def is_full(self):
        """
        Checks if the queue is full.
        """
        return self.count == self.size

    def enqueue(self, x):
        """
        Adds an element to the rear of the queue.
        Returns True on success, False on failure (overflow).
        """
        if self.is_full():
            print("Overflow")
            return False
        
        # Calculate the new rear index with wrap-around
        self.rear = (self.rear + 1) % self.size
        self.a[self.rear] = x
        self.count += 1
        return True

    def dequeue(self):
        """
        Removes and returns the element from the front of the queue.
        Returns None on failure (underflow).
        """
        if self.is_empty():
            print("Underflow")
            return None
        
        # Store the value to be returned
        val = self.a[self.front]
        # Calculate the new front index with wrap-around
        self.front = (self.front + 1) % self.size
        self.count -= 1
        return val

    def front_val(self):
        """
        Returns the element at the front without removing it.
        Returns None if the queue is empty.
        """
        if self.is_empty():
            return None
        return self.a[self.front]

    def to_list(self):
        """
        Returns a list of the queue elements in logical, FIFO order.
        """
        res = []
        idx = self.front
        for _ in range(self.count):
            res.append(self.a[idx])
            # Move to the next index with wrap-around
            idx = (idx + 1) % self.size
        return res

# --- Demonstration of Circular Queue Wrap-Around Behavior ---
print("--- Circular Queue Demonstration (Size 5) ---")
cq = CircularQueue(5)

# Enqueue 4 elements
for x in [10, 20, 30, 40]:
    cq.enqueue(x)
print('start   ->', cq.to_list())        

# Dequeue 2 elements
print('dequeue ->', cq.dequeue())        
print('dequeue ->', cq.dequeue())        
print('mid     ->', cq.to_list())        

# Enqueue 2 new elements (50 and 60). 
# Since 10 and 20 were removed, the queue is now [30, 40, 50, 60]
# The new elements 50 and 60 will wrap around to the beginning of the underlying array.
cq.enqueue(50)
cq.enqueue(60)           
print('after   ->', cq.to_list())        

# Try to enqueue one more (this should cause overflow as size is 5)
cq.enqueue(70)

print('front   ->', cq.front_val())
print('state   ->', 'front=', cq.front, 'rear=', cq.rear, 'count=', cq.count, 'array=', cq.a)