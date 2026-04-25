# Bubble Sort : Ismai hum har aik iteration pe do consecutive elements ko compare karte hai aur agar donou mai se pehla element bada ho toh swap hojate hai otherwise not
arr = [24,58,11,67,97,43]

for i in range(0,len(arr)):
    for j in range(i+1,len(arr)):
        if arr[i] > arr[j] :
            arr[i], arr[j] = arr[j], arr[i]

print(arr)