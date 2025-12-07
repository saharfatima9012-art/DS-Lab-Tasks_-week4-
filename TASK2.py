class ArrayQueue:
    def __init__(self, size):
        self.size = size                 # total capacity
        self.a = [None] * size           # fixed-size storage (Array)
        self.front = 0                   # index of current front
        self.rear = -1                   # index of last filled position
        self.count = 0                   # number of current elements
    
    def is_empty(self):
        return self.count == 0
    
    def is_full(self):
        return self.count == self.size
    
    def enqueue(self, x):
        if self.is_full():
            print("Overflow: Queue is full")
            return False
        
        # Circular Logic: Rear ko aage badhao aur size se Modulo (%) kar do
        self.rear = (self.rear + 1) % self.size
        
        self.a[self.rear] = x            # place new element
        self.count += 1
        return True
    
    def dequeue(self):
        if self.is_empty():
            print("Underflow: Queue is empty")
            return None
        
        val = self.a[self.front]         # read front
        self.a[self.front] = None        # (Optional) Cell ko saaf kar do
        
        # Circular Logic: Front ko aage badhao aur size se Modulo (%) kar do
        self.front = (self.front + 1) % self.size
        
        self.count -= 1
        return val
    
    def front_val(self):
        if self.is_empty():
            return None
        return self.a[self.front]

# --- Demo Run ---
aq = ArrayQueue(5)
print(f"Initial array: {aq.a}")

print("\n--- Enqueue Operations ---")
aq.enqueue(10); # Rear = (0+1)%5 = 1 | Front = 0
aq.enqueue(20); # Rear = (1+1)%5 = 2 | Front = 0
aq.enqueue(30); # Rear = (2+1)%5 = 3 | Front = 0

print(f"Current array: {aq.a}") 
print(f"State: count={aq.count}, front={aq.front}, rear={aq.rear}")

print("\n--- Dequeue Operations ---")
print('dequeue ->', aq.dequeue())        # Removes 10, Front = (0+1)%5 = 1
print('dequeue ->', aq.dequeue())        # Removes 20, Front = (1+1)%5 = 2

print("\n--- Final State ---")
print('front   ->', aq.front_val())      # Expected: 30
print('state   ->', 'count=', aq.count, 'front=', aq.front, 'rear=', aq.rear)
print('Underlying Array:', aq.a)