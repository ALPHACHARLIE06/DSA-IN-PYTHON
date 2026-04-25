from SLLCode import *

class Stack:
    def __init__(self):
        self.mylist= SinglyLinkedList()

    def is_empty(self):
        return self.mylist.is_empty()
    
    def push(self,num):
        self.mylist.insert_at_first(num)

    def pop(self):
        if not self.is_empty():
            val = self.mylist.start.item
            self.mylist.delete_first()
            return val
        else:
            raise IndexError("stack is empty")
    
    def peek(self):
        if not self.is_empty():
            return self.mylist.start.item
    
    def size(self):
        return self.mylist.size()
    
S= Stack()
S.push(10)
S.push(20)
S.push(30)
S.push(40)
S.push(50)

print(S.peek())
print(S.pop())
print(S.size())
