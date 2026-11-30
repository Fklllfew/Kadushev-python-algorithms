class Node():
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None

class doublearr():
    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0

    def __len__(self):
        return self.length

    def insert(self, value, position):
        node = Node(value)
        
        if self.head == None:
            self.head = node
            self.tail = node
            self.length += 1
            return

        if position == 0:
            node.next = self.head
            self.head.prev = node
            self.head = node
            self.length += 1
            return

        if position == self.length:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node
            self.length += 1
            return

        current = self.head
        for _ in range(position):
            current = current.next
        node.prev = current.prev
        node.next = current
        current.prev.next = node
        current.prev = node

        self.length += 1

    def get(self, position):
        if position >= self.length // 2:
            current = self.tail
            for _ in range(self.length - 1 - position):
                current = current.prev
            return current.value
        
        else:
            current = self.head
            for _ in range(position):
                current = current.next
            return current.value

    def remove(self, position):
        if self.length == 1:
            self.head = None
            self.tail = None
        elif position == 0:
            self.head = self.head.next
            self.head.prev = None
        elif position == self.length - 1:
            self.tail = self.tail.prev
            self.tail.next = None
        else:
            current = self.head
            for _ in range(position):
                current = current.next
            current.prev.next = current.next
            current.next.prev = current.prev

        self.length -= 1
        return

        

    