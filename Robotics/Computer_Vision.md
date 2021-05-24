- motion vector: we want to minimize the number of bits for representing a pixel in a given frame
  - frame is an image at a given time
  - If this is the first frame, don't do anything
  - For second frame
    1. say you have NxN pixel blocks
    2. You search an NxN block in the previous frame, such that
      the average pixel-by-pixel intensitity difference is minimum
    3. The displacement between the two blocks is "motion vector"
  - Search algorithm will quickly find that displacement



- Intro to computer vision (free course on Coursera)
  1. https://classroom.udacity.com/courses/ud810


- Computer Vision
  - link: https://web.stanford.edu/class/cs231a/syllabus.html
  - what is camera calibration: 
    - pose, focal length

  - recovering 3D models of the environment: Armeni etal.2016
  - Image Processing Basics  
    1. Histogram, histogram equilization
    2. thresholding
    3. Convolution
    4. Sharpening & edge detection
    5. morphological operations
    6. Image Pyramids
  - Practice: 
    1. Corner Detection
    2. Keypoint matching
    3. App using keypoints
  - Segmentation
    1. contiyrs
    2. Contour property
    3. Line detection, circle detection, blob detection
    4. watershed segmentation
  - people counting 
    1. Line passing the horizontal line
    2. OpenCV tracking API, filtering by color
    3. Moving object tracking
  - Object Detection  
    1. Cascade Classifier
    2. HOG: pedestrian 
    3. OpenCV tracking API, filtering by color
  - Moving object tracking- Object Detection 
    1. Cascade Classifier
    2. HOG: pedestrian Line passing the horizontal line
    2. OpenCV tracking API, filtering by color
    3. Moving object tracking
  - Object Detection  
    1. Cascade Classifier
    2. HOG: pedestrian Line passing the horizontal line
    2. OpenCV tracking API, filtering by color
    3. Moving object tracking
  - Object Detection  
    1. Cascade Classifier
    2. HOG: pedestrian
    3. Deep Learning Model
