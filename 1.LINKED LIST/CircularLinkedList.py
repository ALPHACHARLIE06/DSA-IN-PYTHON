class Node:
    def __init__(self, item=None, next=None):
        self.item = item
        self.next = next


class CircularLinkedList:
    def __init__(self):
        self.last = None

    def is_empty(self):
        return self.last is None

    def insert_at_start(self, data):
        n = Node(data)
        if self.is_empty():
            n.next = n
            self.last = n
        else:
            n.next = self.last.next
            self.last.next = n

    def insert_at_last(self, data):
        n = Node(data)
        if self.is_empty():
            n.next = n
            self.last = n
        else:
            n.next = self.last.next
            self.last.next = n
            self.last = n   

    def search(self, data):
        if self.is_empty():
            return None

        temp = self.last.next
        while True:
            if temp.item == data:
                return temp
            temp = temp.next
            if temp == self.last.next:
                break
        return None

    def insert_after(self, prev_node, data):
        if prev_node:
            n = Node(data, prev_node.next)
            prev_node.next = n
            if prev_node == self.last:
                self.last = n

    def delete_first(self):
        if self.is_empty():
            return
        if self.last.next == self.last:
            self.last = None
        else:
            self.last.next = self.last.next.next

    def delete_last(self):
        if self.is_empty():
            return
        if self.last.next == self.last:
            self.last = None
        else:
            temp = self.last.next
            while temp.next != self.last:
                temp = temp.next
            temp.next = self.last.next
            self.last = temp

    def delete_item(self, data):
        if self.is_empty():
            return

        curr = self.last.next
        prev = self.last

        while True:
            if curr.item == data:
                if curr == self.last:
                    self.delete_last()
                elif curr == self.last.next:
                    self.delete_first()
                else:
                    prev.next = curr.next
                return
            prev = curr
            curr = curr.next
            if curr == self.last.next:
                break

    def print_list(self):
        if self.is_empty():
            print("List is empty")
            return

        temp = self.last.next
        while True:
            print(temp.item, end=" ")
            temp = temp.next
            if temp == self.last.next:
                break
        print()

    def __iter__(self):
        return CLLIterator(self.last)


class CLLIterator:
    def __init__(self, last):
        self.last = last
        self.current = last.next if last else None
        self.started = False

    def __iter__(self):
        return self

    def __next__(self):
        if self.current is None:
            raise StopIteration

        if self.current == self.last.next and self.started:
            raise StopIteration

        self.started = True
        data = self.current.item
        self.current = self.current.next
        return data


C1=CircularLinkedList()
C1.insert_at_last(10)
C1.insert_at_last(20)
C1.insert_at_start(5)
C1.insert_after(C1.search(10),15)
C1.print_list()
C1.delete_item(20)
C1.print_list()