class Deque:

    def __init__(self):
        self.items = []
        self.count = 0

    def is_empty(self):
        return self.count == 0
    
    def insert_front(self,data):
        self.items.insert(0, data)
        self.count +=1
    
    def insert_rear(self,data):
        self.items.append(data)
        self.count+=1

    def delete_front(self):
        if self.is_empty():
            raise IndexError("Empty Deque")
        
        else:
            self.items.pop(0)
        self.count -=1
    
    def delete_rear(self):
        if self.is_empty():
            raise IndexError("Empty Deque")
        
        else:
            self.items.pop()
        self.count-=1
    
    def get_front(self):
        if self.is_empty():
            raise IndexError("Empty Deque")
        else:
            return self.items[0]
        
    def get_rear(self):
        if self.is_empty():
            raise IndexError("Empty Deque")
        
        else:
            return self.items[-1]
        
    def size(self):
        return self.count
    
    