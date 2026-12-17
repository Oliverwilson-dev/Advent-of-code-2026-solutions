## Overview

### Part 1

Iterates through each char in "roygbv" and calculates the distance between the current char and current instruction
It then moves the current index forward by the distance(wraps around after 6) and adds the distance to a running total

### Part 2

Firstly note that it is better to group characters into contigous blocks
This is because if the current char matches the current instruction then there will be a distance of 6
This means we should prioritise having a chain of these movements take for example the instructions
    - "ror"
This would result in a distance of 12 since
    - "r" -> 6
    - "o" -> 1
    - "r" -> 5
Now consider grouping the "r"s
    - "r" -> 6
    - "r" -> 6
    - "o" -> 1
This now gives a distance of 13 which is an optimal solution for maximising distance

Now to find the optimal block ordering we want to find a 6 digit string that maximises the distance for each char from "roygbv"

Firstly since the first char is "r" we know the furthest distance we can get is 6
Now at "r" the furthest char from "r" that isnt "r" is "v"(distance of 5 ie the char before "r")
From here we know the next char will be the char before the current char in "roygbv" eg after "v" is "b" and after "b" is "g" and so on

If we continue this we get an optimal block ordering of "rvbgyo"

Therfore we then count the occourances of of each char then group them into contigous blocks using the optimal block ordering

## Time complexity

### Part 1 - Time

Overall O(n)

### Part 1 - Space

Overall O(1)

### Part 2 - Time

Overall O(n)

### Part 2 - Space

Overall O(n)
