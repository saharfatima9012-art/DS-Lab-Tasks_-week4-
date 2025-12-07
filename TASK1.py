class Queue:
    def __init__(self):
        self.items = []
        print("Init ->", self.items)

    def is_empty(self):
        return len(self.items) == 0

    def enqueue(self, x):
        self.items.append(x)
        print(f"enqueue({x}) ->", self.items)

    def dequeue(self):
        if self.is_empty():
            print("dequeue() -> Underflow (None) |", self.items)
            return None
        
        val = self.items.pop(0)
        print(f"dequeue() -> {val} |", self.items)
        return val

    def front(self):
        if self.is_empty():
            print("front() -> None |", self.items)
            return None
        print("front() ->", self.items[0], "|", self.items)
        return self.items[0]


# quick test with step-by-step tracing
q = Queue()
q.enqueue(10)
q.enqueue(20)
_ = q.dequeue()
_ = q.front()
print('is_empty ->', q.is_empty())