class Node:
    def __init__(self, prev=None, item=None, next=None):
        self.prev = prev
        self.item = item
        self.next = next

class DoublyLinkedList:
    def __init__(self, start=None):
        self.start = start

    def is_empty(self):
        return self.start is None
    
    def Search(self, data):
        temp=self.start
        while temp is not None:
            if temp.item == data:
                return temp
            temp = temp.next
        return None
    
    def insert_at_start(self, data):
        n=Node(None, data, self.start)
        if not self.is_empty():
            self.start.prev=n
        self.start=n
    
    def insert_at_last(self, data):
        temp=self.start
        while temp.next is not None:
            temp =temp.next
        n=Node(temp,data,None)
        if temp==None:
            self.start=n
        else:
            temp.next=n
    
    def insert_after(self, prev_node, data):
        if prev_node is not None:
            n=Node(prev_node, data, prev_node.next)
        prev_node.next.prev=n
        prev_node.next=n

    def delete_first(self):
        if self.start is not None:
            self.start=self.start.next
            if self.start is not None:
                self.start.prev=None
    
    def delete_last(self):
        temp=self.start
        if self.start==None:
            pass
        elif self.start.next==None:
            self.start=None
        else:
            temp=self.start
            while temp.next is not None:
                temp=temp.next
            temp.prev.next=None
    
    def delete_node(self, data):
        if self.start==None:
            pass
        else:
            temp=self.start
            while temp is not None:
                if temp.item==data:
                    if temp.next is not None:
                        temp.next.prev=temp.prev
                        if temp.prev is not None:
                            temp.prev.next == temp.next
                        else:
                            self.start=temp.next
                        break
    
    def Print_List(self):
        temp=self.start
        while temp is not None:
            print(temp.item, end=" ")
            temp=temp.next
        print()

    def __iter__(self):
        return DLLIterator(self.start)
    
class DLLIterator:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if not self.current:
            raise StopIteration
        data = self.current.data
        self.current = self.current.next
        return data
    
D1=DoublyLinkedList()
D1.insert_at_start(10)
D1.insert_at_start(20)
D1.insert_at_last(5)
D1.delete_first()
D1.Print_List()

    