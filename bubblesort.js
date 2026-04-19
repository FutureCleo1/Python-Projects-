
function getSize(array) {
    return array.length;
}

// Bubble Sort function
function bubbleSort(array) {
    let size = getSize(array);
    let temp;

    for (let i = 0; i < size - 1; i++) {
        for (let j = 0; j < size - i - 1; j++) {
            if (array[j] > array[j + 1]) {
                temp = array[j];
                array[j] = array[j + 1];
                array[j + 1] = temp;
            }
        }
    }
}

let array = [34, 56, 4, 10, 77, 51, 93, 30, 5, 52];

console.log("Unsorted Array");
for (let i = 0; i < getSize(array); i++) {
    process.stdout.write(array[i] + " ");
}

bubbleSort(array);
console.log("\n\nSorted Array");
for (let i = 0; i < getSize(array); i++) {
    process.stdout.write(array[i] + " ");
}