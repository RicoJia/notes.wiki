## Basic Modeling
1. Discriminative Model: 
    - Discriminative: gets a good decision boundary
    - Say now you have a picture, what's the likelihood of a pixel being skin pixel? (Belong to a class?)
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/122693286-d6c40100-d1fe-11eb-8f34-0586c00da910.jpeg" height="height" width="width"/>
    <figcaption align="center"></figcaption>
    </p>

    - Important note
      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/122693282-d62b6a80-d1fe-11eb-854c-2a05081e5fa0.jpeg" height="height" width="width"/>
      <figcaption align="center">Maximizing P(measurment|class), posterior, => Max(likelihood density*prior)</figcaption>
      </p>

2. Generative Model is purely probablistic, came from a time when computers are sparse. Trying to Build representative probability model.  
    1. Build a model for each category. Then see which model fits the best. Discriminative: generate a decision boundary, model the posterior.
    1. Use mixture of Gaussians for modelling. Parameterized models are great for small training data. 
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/122693596-12ab9600-d200-11eb-843f-9ea943e68eab.jpeg" height="400" width="width"/>
    <figcaption align="center"></figcaption>
    </p>


    2. KNN is good for larger training data
- Other Advantages: 
    1. Use prior knowledge, firm Probablistic Grounding
    2. Later models do not interfere with the previous ones. 
    3. You can generate models as well!
- Disadvantages: 
    1. where to get priors? 
    2. Doesn't cover the hard cases. 
    3. If you have lots of data, doesn't help. 
    4. Work with low number of dimensions. 


### PCA (Similar to Least Square Error)
- Definition
  <p align="center">
  <img src="https://user-images.githubusercontent.com/39393023/122696913-d846f680-d209-11eb-9a72-6e3b6da34736.jpeg" height="500" width="width"/>
  <figcaption align="center">1st, 2nd... Principle components are axis of "maximum variance, i.e, least square error"</figcaption>
  </p>

- Set up a line: we need to normalize (a,b) first. We can write any function with a positive d. **Errata: should be d**
  <p align="center">
  <img src="https://user-images.githubusercontent.com/39393023/122696574-024be900-d209-11eb-98f8-80b22877bb9a.jpeg" height="height" width="width"/>
  <figcaption align="center">Another way to look at a line - ax+by-d2 = 0</figcaption>
  </p>

- This axis, should be the axis for "least inertia" (inertia is proportional to their distance away from the axis.). **Errata: below we mean to get least square error, not least mean square error, so no additional 1/n.** This is equivalent to **shifting the axis to (x_bar, y_bar), then getting projection onto (a,b)**
  <p align="center">
  <img src="https://user-images.githubusercontent.com/39393023/122696576-02e47f80-d209-11eb-852f-0f114808732e.jpeg" height="" width="width"/>
  <figcaption align="center">Set up for Square Error</figcaption>
  </p>

- Least Square Error Problem -> Maximizing Projection. The above can be seen as: minimizing projection onto n, with the origin being shifted to the mean. **Note: B has been shifted to (x_bar, y_bar)**
  <p align="center">
  <img src="https://user-images.githubusercontent.com/39393023/123447346-5a834200-d59f-11eb-8e3f-7aef99694f02.jpeg" height="500" width="width"/>
  <figcaption align="center">Finding out that axis n is the eigenvector of a group of points</figcaption>
  </p>

- Another way to look at this is: we're getting the principle axes of the covariance matrix, which is ```B'TB'```
  <p align="center">
  <img src="https://user-images.githubusercontent.com/39393023/122952063-61ae1400-d343-11eb-8c08-578cba8d5471.jpg" height="700" width="width"/>
  <figcaption align="center">caption</figcaption>
  </p>

    - Definition of covariance matrix
      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/123126035-ac489280-d40e-11eb-98de-aa463d4d7e3c.jpeg" height="100" width="width"/>
      <figcaption align="center"></figcaption>
      </p>

      <p align="center">
      <img src="https://user-images.githubusercontent.com/39393023/123126041-ace12900-d40e-11eb-80eb-c332bc3b4f5a.jpeg" height="150" width="width"/>
      <figcaption align="center">Var(v)=v*sigma*v^T</figcaption>
      </p>



- Using Lagrange Multiplier, one can find that the axis is the eigenvector of the group of points. **Errata: below del n should really be gradient, that it, del(x)**
  <p align="center">
  <img src="https://user-images.githubusercontent.com/39393023/122947805-0f1f2880-d340-11eb-9a06-ca36bf377d75.jpeg" height=400 width="width"/>
  <figcaption align="center">Let's Maximize Projection Instead of Distance</figcaption>
  </p>

- Finally, you can use some of the principle axes to represent points! The eigen-vectors with the largest eigen values **correspond to the longest principle axes**
- Caveat: PCA is only good for a single class of points - cuz that's the principle axes of the **ellipsoid**!

  <p align="center">
  <img src="https://user-images.githubusercontent.com/39393023/122951244-c157ef80-d342-11eb-9ae5-454b250c6e60.png" height="300" width="width"/>
  <figcaption align="center">PCA is only good for a single class of points</figcaption>
  </p>

- Application in recognition: each NxM image is a point in NxM vector space, which is huge! **So we want to get a linear subspace out of that**

- Trick for dimensionality: Each image is a point in the image space, (which is huge). How do we get the eigenvectors of M points? How many distinct eigen-vectors are there?
    - M-1 eigen distinct vectors are there, think about: in 3D, if I shift my origin between 2 points, I get 1 ev, if there're 3 points, I get 2.
    - **Note in below derivation, A = B^T**
<p align="center">
<img src="https://user-images.githubusercontent.com/39393023/122958279-53aec200-d348-11eb-8261-e4c48914c204.jpg" height="height" width="width"/>
<figcaption align="center">We get distinct eigen vectors of AAT, then multiply them by A. There should be M-1 of them</figcaption>
</p>

- Question: how did you get the direvative of the vectors?

- Eigen Faces (1911, Turk, Pentland)
    1. Visualize the eigen vectors of those faces
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/123127819-3e9d6600-d410-11eb-811b-13f5cc9a4484.png" height="500" width="width"/>
    </p>

    2. get mean and eigen vectors
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/123127823-3f35fc80-d410-11eb-87df-bc6a186565a0.png" height="500" width="width"/>
    </p>

    - If we subtract an eigen-vector off of an image, or add it back on, this is what we see
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/123128216-92a84a80-d410-11eb-9c07-08d7df968d67.png" height="300" width="width"/>
    </p>

    3. get the coefficients, then reconstruct the image
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/123130021-0565f580-d412-11eb-836d-8a65b2ec2724.jpeg" height="200" width="width"/>
    </p>
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/123130085-157dd500-d412-11eb-8373-4dd4eae5e839.png" height="150" width="width"/>
    <figcaption align="center">Visualization</figcaption>
    </p>

    4. Notes
        1. It's a generative model because you can then classify a face that's closest to a class in the k-dimentional space.
        2. Working not too well if you mix face pics with other pics.
        3. Not working well with misalignment, say eyes are not in the same position
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/123131349-3b57a980-d413-11eb-9556-3b1794740bf5.png" height="200" width="width"/>
        <figcaption align="center">Eyes are not aligned!</figcaption>
        </p>

        4. Not working well with a distribution like this:
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/123131438-50343d00-d413-11eb-8b9b-0e71282ba574.png" height="400" width="width"/>
        <figcaption align="center">On this axis, points are interleaved on this axis!</figcaption>
        </p>




