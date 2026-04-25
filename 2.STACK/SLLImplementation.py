class Node:
    def __init__(self,item=None, next=None):
        self.item= item
        self.next= next
    
class Stack:
    def __init__(self, start=None):
        self.start=start
        self.size=0

    def is_empty(self):
        return self.start == None
    
    def push(self,num):
        n=Node(num,self.start)
        self.start= n
        self.size+=1

    def pop(self):
        if self.is_empty():
            pass
        else:
            self.start = self.start.next
            self.size-=1

    def peek(self):
        if self.is_empty():
            pass
        else:
            return self.start.item
    
    def size(self):
        return self.size
    
