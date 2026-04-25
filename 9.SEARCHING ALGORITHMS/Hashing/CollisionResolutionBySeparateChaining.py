#Creation of Node:
class Node:
    def __init__(self, item=None, next=None):
        self.item = item
        self.next= next

#HashTable Initialization
size = int(input("Enter the Size of HashTable:"))
arr = [None for _ in range(size)]


#Declaring the HashFunction
def hash_function(key):
    return key%size

#Insertion In hashTable
def insertion(key, index):
    n = Node(key)
    n.next = arr[index]
    arr[index] = n

#Deletion in HashTable
def deletion(key):
    index = hash_function(key)

    if arr[index] == None:
        print("No key is not avialable at this location")
    else:
        pass

#Insertion of Elements
numOfElements = int(input("Enter the Number of Elements: "))
for i in range(0,numOfElements):

    key = int(input("Enter The Key:   "))

    index = hash_function(key) #Returns the Adress

    insertion(key, index)
    
    print(f"The key = {key} is Inserted in the HashMap at index = {index}")

#Print the HashTable
for i in range(size):
    print(f"Bucket {i}: ", end=" ")

    temp = arr[i].next

    while temp: 
        print(temp.item, end=" -> ")
        temp = temp.next
    print("None\n")
