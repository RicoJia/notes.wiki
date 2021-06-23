## Camera Models 
1. Lens Model
2. Pin Hole Model 
    - we need a small hole to "confine" lights into a single source. Otherwise light from different sources might be casted on the same spots. 
      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/121828598-b091e480-cc85-11eb-86d7-0001c7dde85f.png" height=200 width="width"/>
      <figcaption align="center">caption</figcaption>
      </p>

      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/121828599-b1c31180-cc85-11eb-93ec-dfdc608a245d.png" height="200" width="width"/>
      <figcaption align="center">Pin Hole provides a Point Light Source</figcaption>
      </p>

    - image is upside down
      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/122293598-ca693c80-cebc-11eb-8b51-29e30eab2ba5.jpeg" height="300" width="width"/>
      <figcaption align="center">Two models</figcaption>
      </p>

2. Diffraction: 2 types - when you have an object large enough, or a slit small enough
  <p align="center">
  <img src="https://user-images.githubusercontent.com/39393023/121829044-103cbf80-cc87-11eb-8c19-5c280855f7b7.png" height="200" width="width"/>
  <figcaption align="center">Small Slit will Produce Diffraction</figcaption>
  </p>

  <p align="center">
  <img src="https://user-images.githubusercontent.com/39393023/121829046-10d55600-cc87-11eb-92e2-52338e486ccc.png" height="200" width="width"/>
  <figcaption align="center">Diffraction is a wave will change its direction</figcaption>
  </p>

3. The Pinhole shouldn't be too big (too much light come in), or too small (diffraction, so light will be too spread out)
  <p align="center">
  <img src="https://user-images.githubusercontent.com/39393023/121829195-7590b080-cc87-11eb-8979-66617cef0f9d.png" height="350" width="width"/>
  <figcaption align="center">Pin hole Shouldn't be too big or Too Small</figcaption>
  </p>


### Camera and Images
1. Thin lens rules: 
    1. object's parallel light will travel thru the focal lens, and will intersect its light from the origin
    2. 1/z1 + 1/z0 = 1/f for an object to be in focus
      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/121830316-62331480-cc8a-11eb-9271-b70066a7c929.jpeg" height="400" width="width"/>
      <figcaption align="center">Lens Model</figcaption>
      </p>

2. Depth of field: the distance between the "closest" and the "furthest" objects that appear sharp on the image. 
    1. The smaller the aperture, the deeper larger DoF. 
      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/121839145-1ccd1200-cc9f-11eb-9b51-788c501935a3.png" height="200" width="Depth of Field has to do with Pin Hole Size"/>
      <figcaption align="center">caption</figcaption>
      </p>
      
      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/121839146-1d65a880-cc9f-11eb-8d93-7d8bbe8ab226.png" height="300" width="width"/>
      <figcaption align="center">The effect of Pinhole Size</figcaption>
      </p>

3. Field of View: f, d. 
    - the longer the focal length, the narrower the FOV
      
      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/121839683-3d499c00-cca0-11eb-8faf-22485a5248e1.png" height="200" width="Field of View"/>
      <figcaption align="center">caption</figcaption>
      </p>

4. In real life, images can be distorted
    - correct distortion
    ![Screenshot from 2021-06-13 23-54-43](https://user-images.githubusercontent.com/39393023/121840855-c3ff7880-cca2-11eb-8dbb-bd1a5ec1ed2c.png)
    - light of different wavelength fall on different places
    https://user-images.githubusercontent.com/39393023/121840954-fa3cf800-cca2-11eb-8812-bf16f0141b75.png


## Computer Vision: Built on Pinhole model 
1. Assume everything is Pinhole Camera: so everything is in focus.

2. Prospective Projection is just 3D world coords to 2D image coords. **However, this mapping may not exactly match what we see, cuz reference system is different**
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

