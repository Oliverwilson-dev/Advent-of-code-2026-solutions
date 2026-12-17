## Overview

This solution uses hash map to map ids to their frequencies for quick lookup and updates
It then uses a min-heap to find the 3 largest ids
Then multiplies each id in in the heap together and returns the result

Part 2 takes the same approach but uses a max-heap instead to find k-smallest elements(k=3)

## Complexity

### Time complexity 

Overall: O(n)

### Space complexity 

Overall: O(n)
