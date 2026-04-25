class Node:
    def __init__(self,item=None, next=None):
        self.item = item
        self.next = next

class SinglyLinkedList:
    def __init__(self,start=None):
        self.start = start
    
    def is_empty(self):
        return self.start is None
    
    def insert_at_first(self, data):
        n=Node(data, self.start)
        self.start=n

    def insert_at_last(self, data):
        n=Node(data)
        if not self.is_empty():
            temp=self.start
            while temp.next:
                temp=temp.next
            temp.next=n
        else:
            self.start=n
    
    def SearchNode(self, data):
        temp=self.start
        while temp:
            if temp.item==data:
                return temp
            temp=temp.next
        return None
    
    def insert_after_node(self, prev_node, data):
        if prev_node is not None:
            n=Node(data, prev_node.next)
            prev_node.next=n

    def Print_List(self):
        temp=self.start
        while temp:
            print(temp.item, end=" -> ")
            temp=temp.next
        print("None")

    def delete_first(self):
        if self.start is not None:
            self.start=self.start.next 
    
    def delete_last(self):
        if self.start is None:
            pass
        elif self.start.next is None:
            self.start=None
        else:
            temp=self.start
            while temp.next.next:
                temp=temp.next
            temp.next=None

    def delete_node(self, data):
        if self.start is None:
            return
        if self.start.item==data:
            self.start=self.start.next
            return
        temp=self.start
        while temp.next:
            if temp.next.item==data:
                temp.next=temp.next.next
                return
            temp=temp.next

    def __iter__(self):
        return SLLIterator(self.start)
    
class SLLIterator:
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
    

S1=SinglyLinkedList()
S1.insert_at_last(10)
S1.insert_at_last(20)   
S1.insert_at_first(5)
S1.insert_at_last(30)
S1.Print_List()
