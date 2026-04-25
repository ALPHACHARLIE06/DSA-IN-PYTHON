class Node:
    def __init__(self, prev=None, item=None, next=None):
        self.prev = prev
        self.item = item
        self.next = next

class CircularDoublyLinkedList:
    def __init__(self, start=None):
        self.start = start

    def is_empty(self):
        return self.start is None
    
    def insertion_at_start(self,num):
        n=Node(None, num , None)
        if self.is_empty():
            n.prev=n
            n.next=n
            self.start=n
        else:
            n.prev=self.start.prev
            n.next=self.start
            self.start.prev.next=n
            self.start.prev=n
            self.start=n
    
    def insertion_at_end(self,num):
        n=Node(None, num, None)

        if self.is_empty():
            n.prev=n
            n.next=n
            self.start=n
        
        else:
            n.prev=self.start.prev
            n.next=self.start
            self.start.prev.next=n
            self.start.prev=n
        
    def Search(self, num):
        if self.is_empty():
            return 

        elif self.start.next==self.start:
            if self.start.item==num:
                return None
        
        else:
            temp=self.start
            while temp.next != self.start:
                if temp.item==num:
                    return temp
                temp=temp.next
            if temp.item==num:
                return temp

            return None
    
    def insert_after(self, temp, num):
        if temp is not None:
            if temp.next == self.start:
                self.insertion_at_end(num)
            else:
                n=Node(temp, num , temp.next)
                temp.next.prev=n
                temp.next=n

    def Print_List(self):
        temp=self.start
        while temp.next != self.start:
            print(temp.item, end=" ")
            temp=temp.next
        print(temp.item)
    
    def delete_first(self):
        if self.start==None:
            pass
        elif self.start.next==self.start:
            self.start=None
        else:
            self.start.prev.next=self.start.next
            self.start.next.prev=self.start.prev
            self.start=self.start.next
    
    def delete_last(self):
        if self.start == None:
            pass
        elif self.start.next==self.start:
            self.start=None
        else:
            self.start.prev.prev.next=self.start
            self.start.prev=self.start.prev.prev
    
    def delete_item(self, num):
        if self.start==None:
            pass
        else:
            if self.start.item==num:
                self.delete_first()
            elif self.start.prev.item==num:
                self.delete_last()
            else:
                temp=self.start
                while temp.next != self.start:
                    if temp.item==num:
                        temp.prev.next=temp.next
                        temp.next.prev=temp.prev
                    temp=temp.next
    
    def __iter__(self):
        return CDLLIterator(self.start)
    
class CDLLIterator:
    def __init__(self, start):
        self.current = start
        self.start = start
        self.count = 0

    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current is None:
            raise StopIteration
        if self.current == self.start and self.count == 1: 
            raise StopIteration
        else:
            self.count=1
        num= self.current.item
        self.current= self.current.next
        return num
    
C1 = CircularDoublyLinkedList()
C1.insertion_at_end(10)
C1.insertion_at_end(20)
C1.insertion_at_start(5)
C1.Print_List()  # Output: 5 10 20

for i in C1:
    print(i)  # Output: 5 10 20
    