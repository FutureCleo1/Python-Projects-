# Bubble Sort Program in R

# Initialize the array
array <- c(34, 56, 4, 10, 77, 51, 93, 30, 5, 52)

# Print unsorted array
print("Unsorted Array")
print(array)

# Function to determine size of array
n <- length(array)

# Bubble Sort Algorithm
for (i in 1:(n-1)) {
  for (j in 1:(n-i)) {
    if (array[j] > array[j+1]) {
      temp <- array[j]
      array[j] <- array[j+1]
      array[j+1] <- temp
    }
  }
}

# Print sorted array
print("Sorted Array")
print(array)