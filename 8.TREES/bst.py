class Node:
    def __init__(self, left=None, item=None, right=None):
        self.left=left
        self.item=item
        self.right=right


class BST:
    def __init__(self, root=None):
        self.root=root
        self.len = 0
    # return whether the tree is empty
    def is_empty(self):
        return self.root == None
    # inserts the element at the terminal node
    def insert(self, data):
        n=Node(None, data, None)
        if self.is_empty():
            self.root=n
        
        else:
            temp = self.root
            parent=None
            while temp:
                parent=temp
                if data < temp.item:
                    temp = temp.left
                else:
                    temp = temp.right
            if data < parent.item:
                parent.left = n
            else:
                parent.right = n
        self.len +=1
    # searches for the node with node.item==data
    def search(self, data):
        temp = self.root
        while temp:
            if data < temp.item:
                temp = temp.left
            elif data == temp.item:
                return temp
            else:
                temp = temp.right
            
        return None
    
    #Inorder Traversing
    def inorder(self):
        self.Inorder(self.root)
    
    def Inorder(self, node):
        if node == None:
            return 
        self.Inorder(node.left)
        print(node.item, end=" ")
        self.Inorder(node.right)
    #Preorder Traversing
    def preorder(self):
        self.Preorder(self.root)
    
    def Preorder(self, node):
        if node == None:
            return 
        print(node.item, end=" ")
        self.Preorder(node.left)
        self.Preorder(node.right)

    #Postorder Traversing
    def postorder(self):
        self.Postorder(self.root)

    def Postorder(self, node):
        if node == None:
            return

        self.Postorder(node.left)
        self.Postorder(node.right)
        print(node.item, end=" ")
    # Breadth First Search Traversing
    def bfs(self):
        queue = [self.root]
        while queue != []:
            temp = queue.pop(0)
            print(temp.item,end=" ")
            if temp.left != None:
                queue.append(temp.left)
            if temp.right != None:
                queue.append(temp.right)
                
    #Minimum Element
    def min(self):
        temp = self.root
        if self.is_empty():
            return None
        while temp.left:
            temp = temp.left
        return temp.item
    
    #Maximum Element
    def max(self):
        temp = self.root
        if self.is_empty():
            return None
        while temp.right:
            temp = temp.right
        return temp.item

    #Deletion of element

    def delete(self, data):
        temp = self.root
        parent = None

        while temp:
            if data < temp.item:
                parent = temp
                temp = temp.left
            elif data > temp.item:
                parent = temp
                temp = temp.right
            else:
                if temp.left == None and temp.right == None:
                    #code for the deletion of node with 0 child
                    if parent == None:
                        self.root = None
                    else:
                        if parent.left == temp:
                            parent.left = None
                        else:
                            parent.right = None
                    self.len -=1
                    

                elif (temp.left == None and temp.right != None) or (temp.left != None and temp.right == None):
                    #code for the deletion of node with 1 child
                    if parent == None:
                        if temp.left == None:
                            self.root = temp.right
                        else:
                            self.root = temp.left
                    else:
                        if parent.left == temp:
                            if temp.left == None:
                                parent.left = temp.right
                            else:
                                parent.left = temp.left
                        else:
                            if temp.left == None:
                                parent.right = temp.right
                            else:
                                parent.right = temp.left
                    self.len -=1
                    
                            

                else:
                    #code for the deletion of node with 2 child
                    pred = temp.left
                    parent_pred = None
                    while pred.right:
                        parent_pred = pred
                        pred = pred.right
                    temp.item  = pred.item
                    if parent_pred is None:
                        temp.left = pred.left
                    else:
                        parent_pred.right = pred.left
                    self.len -=1
                    
                break
    
    def size(self):
        return self.len

        




        

T1= BST()
T1.insert(70)
T1.insert(10)
T1.insert(25)
T1.insert(90)
T1.insert(60)
T1.insert(40)
T1.insert(100)
T1.insert(45)

T1.inorder()
print()
# T1.preorder()
# print()
# T1.postorder()

# print(T1.min())
# print(T1.max())

# T1.delete(45)
# T1.delete(70)
T1.inorder()
print()
print(T1.size())
T1.bfs()