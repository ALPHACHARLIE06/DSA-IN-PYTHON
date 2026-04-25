class Node:

    def __init__(self, prev = None, item = None, next = None):
        self.prev = prev
        self.item = item
        self.next = next
    
class Deque:
    
    def __init__(self):
        self.front = None
        self.rear = None
        self.count = None
    
    def is_empty(self):
        return self.count == 0
    
    def insert_front(self, data):
        if self.is_empty():
            n  = Node(None, data, None) 
            self.rear = n
            self.front = n
        else:
            n = Node(None, data, self.front)
            self.front.prev = n
            self.front = n
        self.count +=1

    def insert_rear(self, data):
        if self.is_empty():
            n = Node(None, data, None)
            self.rear = n
            self.front = n
        else:
            n = Node(self.rear, data, None)
            self.rear.next = n
            self.rear = n
        self.count +=1

    def delete_front(self):
        if self.is_empty():
            raise IndexError("Empty Deque")
        
        elif self.rear == self.front:
            self.rear = None
            self.front = None
        else:
            self.front = self.front.next
            self.front.prev = None
        self.count -=1
    
    def delete_rear(self):
        if self.is_empty():
            raise IndexError("Empty Deque")
        elif self.rear == self.front:
            self.rear = None
            self.front = None
        else:
            self.rear = self.rear.prev
            self.rear.next = None
        self.count -= 1

    def get_front(self):
        if self.is_empty():
            raise IndexError("Empty Deque")
        
        else:
            return self.front.item
        
    def get_rear(self):
        if self.is_empty():
            raise IndexError("Empty Deque")
        
        else:
            return self.rear.item
        
    def size(self):
        return self.count
        