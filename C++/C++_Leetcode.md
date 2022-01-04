========================================================================
##Sort 
========================================================================
#### Quick Sort: 
1. std::partition: reorder elements [beg, end), elements satify the predicate will be put left (inside order NOT preserved). returns the first element of the second group. 
    ```cpp
    #include <algorithm>
    // Bad Example: 
    auto first_it = std::partition(ls.begin(), ls.end(), [&pivot](const int& i){return i < pivot; }); // is first_it the pivot? Not necessarily, because the order of the right-hand side might be screwed up!
    ```
    - So you need to partition on array NOT including the pivot, then splice onto it (for list), or do insert (vector)

2.  what would you wish to do when you're stuck?
    - first is to know how exactly the algorithm works. Coming to realize we need splicing was a big change.
    - naming could be more descriptive, we think with names!
    - debug with the simplest case: it shouldn't be any simpler,e.g, array with two elements.
    - coming back to the basic concepts: "does the iterator point to a different element after std::partition, or list::splice?"

========================================================================
## Misc 
========================================================================
1. Odd string and even string for palindrome:
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/147957269-8d063c4f-8e7b-4c59-8b1f-f104a065159a.jpeg" height="400" width="width"/>
    </p>

2. Binary Search: use recursion. While loop: exit condition needs to be checked after recursion
