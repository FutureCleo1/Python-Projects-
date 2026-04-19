<!DOCTYPE html>
<html>
<head>
    <title>Bubble Sort Result</title>
</head>
<body>

<?php

// Receive array from HTML form
$array = explode(",", $_POST['array']);

// Function to determine size of array
$size = count($array);

// Print Unsorted Array
echo "<h3>Unsorted Array:</h3>";
for ($i = 0; $i < $size; $i++) {
    echo $array[$i] . " ";
}

// Bubble Sort Algorithm
for ($i = 0; $i < $size - 1; $i++) {
    for ($j = 0; $j < $size - $i - 1; $j++) {
        if ($array[$j] > $array[$j + 1]) {
            $temp = $array[$j];
            $array[$j] = $array[$j + 1];
            $array[$j + 1] = $temp;
        }
    }
}

// Print Sorted Array
echo "<h3>Sorted Array:</h3>";
for ($i = 0; $i < $size; $i++) {
    echo $array[$i] . " ";
}

?>

</body>
</html>