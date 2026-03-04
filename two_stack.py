class Stack:

    def __init__(self):
        self.data = []

    def push(self, value):
        self.data = self.data + [value]

    def pop(self):
        top = self.data[-1]
        self.data = self.data[:-1]
        return top

    def peek(self):
        return self.data[-1]

    def is_empty(self):
        return len(self.data) == 0


class MyQueue:

    def __init__(self):
        self.inbox  = Stack()  # for enqueue
        self.outbox = Stack()  # for dequeue / peek

    def enqueue(self, value):
        self.inbox.push(value)

    def dequeue(self):
        if self.outbox.is_empty():
            while not self.inbox.is_empty():
                self.outbox.push(self.inbox.pop())
        return self.outbox.pop()

    def peek(self):
        if self.outbox.is_empty():
            while not self.inbox.is_empty():
                self.outbox.push(self.inbox.pop())
        return self.outbox.peek()

    def is_empty(self):
        return self.inbox.is_empty() and self.outbox.is_empty()


# ---- Example Usage ----

queue = MyQueue()
queue.enqueue(1)
queue.enqueue(2)
queue.enqueue(3)

print(queue.dequeue())   # Output: 1
print(queue.peek())      # Output: 2
print(queue.is_empty())  # Output: False

queue.dequeue()
queue.dequeue()

print(queue.is_empty())  # Output: True