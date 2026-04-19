#Chloe Washington
#CSC 308

# Function to return the size of the array
def get_size(array):
    return len(array)

# Bubble Sort Function
def bubble_sort(array):
    n = get_size(array)
    
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if array[j] > array[j + 1]:
                temp = array[j]
                array[j] = array[j + 1]
                array[j + 1] = temp

array = [34, 56, 4, 10, 77, 51, 93, 30, 5, 52]
print("Unsorted array:")
print(array)
bubble_sort(array)
print("Sorted array:")
print(array)