
class Stack(list):
    def is_empty(self):
        return len(self)==0
    
    def push(self, data):
        self.append(data)

    def pop(self):
        if not self.is_empty():
            return super.pop()
        else:
            raise IndexError("stack is empty")
    
    def peek(self):
        if not self.is_empty():
            return self[-1]
        else:
            raise IndexError("Stack is empty")
    
    def Size(self):
        return len(self)
    
    def insert(self, index, data):
        raise AttributeError("No Such Attribute Exists in Stack")
    
    def __str__(self):
        return "stack hidden"
    
    def __repr__(self):
        return "stack hidden"
    

a1= Stack()

a1.push(10)
a1.push(20)
a1.push(30)
a1.push(40)

print(a1.peek())
print(a1) #return stack hidden