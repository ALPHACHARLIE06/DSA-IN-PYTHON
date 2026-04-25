#Initialize the Array:
arr = [None] * 10

# declare the HashFunction

def hash_function(key):
    return key % 10


# Elements to be inserted are : 16, 100, 22, 33, 38, 25, 44

for i in range(0, 7):
    key = int(input("Enter the Key: "))

    index = hash_function(key)

    if arr[index] == None: 
        arr[index] = key
        print(f"The key= {key} is inserted at index= {index}")
    else: 
        print("collision occured!")

    

# print the arr i.e; hashmap

print(arr)


