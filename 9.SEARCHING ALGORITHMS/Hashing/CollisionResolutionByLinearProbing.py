# Collision Resolution By Linear Probing


# Input the Size of teh HashMap:
size = int(input("Enter the Size of the HashMap:"))
vacant = size
# Defining Basic Hash Function:
def Hash_function(key):
    return key % size


def Linear_Probe(index, i):
    return (index + i) % size


# Initializing the Array:
arr = [None] * size

#Enter the Number of elements:
n = int(input("enter the Number of elements to be inserted: "))
# Insertion of Elements:
for ele in range(0, n):
    key = int(input("Enter the Key: "))

    index = Hash_function(key)

    if arr[index] == None: 
        arr[index] = key
        print(f"The key= {key} is inserted at index= {index}")
        vacant -=1

    else: 

        inserted = False

        for i in range(1, size):
            newIndex = Linear_Probe(index, i)

            if arr[newIndex] == None:
                arr[newIndex] = key
                print(f"The key= {key} is inserted at index= {newIndex}")
                vacant -=1
                inserted = True
                break
        if not inserted:
            print(f"Could not insert key= {key}, no empty slot found")
    if vacant == 0: 
        print("The Hashmap is full!")
        break
    
    
# printing the hashmap
print(arr)


