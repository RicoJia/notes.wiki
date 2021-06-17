## Camera Models 
1. Lens Model
2. Pin Hole Model 
<p align="center">
<img src="https://user-images.githubusercontent.com/39393023/122293598-ca693c80-cebc-11eb-8b51-29e30eab2ba5.jpeg" height="300" width="width"/>
<figcaption align="center">Two models</figcaption>
</p>

### Pinhole model Basics
1. Prospective Projection is just 3D world coords to 2D image coords. **However, this mapping may not exactly match what we see, cuz reference system is different**
    - Image reference coords are different
    - cm -> pixel
<p align="center">
<img src="https://user-images.githubusercontent.com/39393023/122293628-d48b3b00-cebc-11eb-838c-53a7d59c2833.jpeg" height="300" width="width"/>
<figcaption align="center">Perspective Projection Basic Transform</figcaption>
</p>

    - Mathematically, to not consider the upside-down image, we place the image plane in Front of the camera (like the symmetry)
### Homogenous Systems
1. Homogenous coords is just in the form (x/w,y/w) -> (x,y,w)

<p align="center">
<img src="https://user-images.githubusercontent.com/39393023/122294338-8f1b3d80-cebd-11eb-8ea8-5b3252cad385.png" height="350" width="width"/>
<figcaption align="center">Perspective Projection in Homogenous Transform</figcaption>
</p>

2. Skewness: Angle between x,y axes of image plane. That's due to camera manufacturing error. 
<p align="center">
<img src="https://user-images.githubusercontent.com/39393023/122299297-6c8c2300-cec3-11eb-99ab-69bda82eaa10.jpeg" height="450" width="width"/>
<figcaption align="center">Skewness in homogenous System</figcaption>
</p>

3. **There are 5 Intrinsics: focal lengths: fl, fk; 2 offsets; 1 skewness**

4. Extrinsics: 6 - 3 from rotation, 3 from translation
<p align="center">
<img src="https://user-images.githubusercontent.com/39393023/122302113-4799af00-cec7-11eb-8897-85dbb51ee080.jpeg" height="300" width="width"/>
<figcaption align="center">Extrinsics: 6 params</figcaption>
</p>

5. Calibration 
    - **The goal of calibration is to know the 6 extrinsics and 5 intrinsics**
    - Because we don't have enough equations, **we measure multiple points, then use SVD to get an optimal M**
    - Note the points **Cannot be on the same plane (degenerate case)** (I think one plane should have at most three points? otherwise each P can be represented by a linear combination of other points) 
      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/122302125-4b2d3600-cec7-11eb-873d-fe47c73a3a22.png" height="height" width="width"/>
      <figcaption align="center">Calibration Rig</figcaption>
      </p>

    - Problem Set up
      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/122309167-6736d480-ced3-11eb-806f-6dcf7928dc40.jpeg" height="600" width="width"/>
      <figcaption align="center">Calibration set up and SVD</figcaption>
      </p>

    - Solution
      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/122309118-51c1aa80-ced3-11eb-9c81-2277cd3759c0.jpeg" height="800" width="width"/>
      <figcaption align="center">Solving for Extrinsics, Intrinsics</figcaption>
      </p>

6. Calibration under distortion
    - Distortion
      <p align="center">
      <img src="https://clickitupanotch.com/wp-content/uploads/2014/06/lens-distortion-graphic.jpg" height="200" width="width"/>
      <figcaption align="center">Distortion</figcaption>
      </p>
    - requires non-linear optimization


6. Parallel lines: in real world if two lines have a given slope, camera with given orientation, they will end up at the same point **on image plane with zero skew, zero offset**
    - **Human eyes will automatically see something in perspective vision**

<p align="center">
<img src="https://user-images.githubusercontent.com/39393023/122302110-46688200-cec7-11eb-8b2a-df768d2106a1.jpeg" height="500" width="width"/>
<figcaption align="center">Parallel Lines Intersect, as long as their slope and camera are given</figcaption>
</p>


## Stereo Views
1. Stereo views = multiple views, and we should find how they're related. 
<p align="center">
<img src="https://user-images.githubusercontent.com/39393023/122312864-b3d1de00-ceda-11eb-8d8e-c6b33bdec6d5.jpeg" height="400" width="width"/>
<figcaption align="center">Epipolar Setup</figcaption>
</p>

2. On 2D, points are ambiguous
<p align="center">
<img src="https://user-images.githubusercontent.com/39393023/122310243-8e8ea100-ced5-11eb-9c4b-4cc3b113ef20.png" height="200" width="width"/>
<figcaption align="center">Points on the same ray from the ray to the optical center are the same point</figcaption>
</p>

3. Estimating shape from scene called "shape from X" used to be popular

4. Simple Epipolar geometry **for estimating depth**
<p align="center">
<img src="https://user-images.githubusercontent.com/39393023/122312866-b46a7480-ceda-11eb-805b-e27c30d10472.jpeg" height="400" width="width"/>
<figcaption align="center">When two same cameras are parallel, if z is infinite, x2-x1 -> 0</figcaption>
</p>

