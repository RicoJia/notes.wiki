
- motion vector: we want to minimize the number of bits for representing a pixel in a given frame
  - frame is an image at a given time
  - If this is the first frame, don't do anything
  - For second frame
    1. say you have NxN pixel blocks
    2. You search an NxN block in the previous frame, such that
      the average pixel-by-pixel intensitity difference is minimum
    3. The displacement between the two blocks is "motion vector"
  - Search algorithm will quickly find that displacement
