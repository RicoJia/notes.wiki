## Basic Calculus
### Direvatives
- Gradient of vectors

  <p align="center">
  <img src="https://user-images.githubusercontent.com/39393023/123293488-a53a8680-d4d9-11eb-98ea-3eb46f9c4da7.jpeg" height="100" width="width"/>
  </p>

  - Look at them element-wise, proof is [here](https://math.stackexchange.com/questions/496060/gradient-of-a-dot-product)

- Gateux Direvative
  - Gateux Direvative, aka directional direvative.

    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/123289503-25f78380-d4d6-11eb-893e-d0ab8c7d5373.JPEG" height="300" width="width"/>
    <figcaption align="center">Small Perterbation with epsilon - Directional Direvative</figcaption>
    </p>

  - examples.
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/123289505-26901a00-d4d6-11eb-8c55-cec466481285.JPEG" height="200" width="width"/>
    <figcaption align="center">caption</figcaption>
    </p>
  - Differentiability **doesn't always match the derivative**
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/123289508-2728b080-d4d6-11eb-820b-e4712281664d.JPEG" height="300" width="width"/>
    <figcaption align="center">Differentiability != The existence of directional Derivative</figcaption>
    </p>

## Optimization
- Lagrange Multiplier
    1. Geometric Intuition: the value of ```f(x,y)``` and the constraint **it must stay on** are tangent to each other.
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/122949585-670a5f00-d341-11eb-8cd1-9055c7238239.png" height="400" width="width"/>
    </p>

    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/122791945-509bcf00-d27f-11eb-8904-e0700dc8a7fb.jpeg" height="500" width="width"/>
    <figcaption align="center">Lagrange Multiplier: Finding extremas of function in a given constraint = finding where they're tangent to each other</figcaption>
    </p>

## Linear Algebra
### Convolution
1. 1D convolution: just flip the kernel, then slide it one by one.
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/131443294-92ccecce-3f36-43f3-a78e-0adcd5a1fb06.jpeg" height="400" width="width"/>
    </p>

2. 2D convolution: Same. But if you got two vectors like these
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/131443295-5022b129-4398-42fe-9517-4c80130bf3e1.jpeg" height="400" width="width"/>
    </p>

### Eigen Vectors are Major and Minor Axes of an Ellipse
1. ```Ax2+Bxy+Cy2=1``` is the generic ellipse, centered at origin. You may get parabolas, if A,B,C doesn't satisfy the "positive definite" condition: for all x,y, Ax2+By2+Cy2 > 0. It can be written as a matrix, M.
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/131083161-4170aa79-2853-412d-a26e-5e37580c5f3b.jpeg" height="600" width="width"/>
    </p>

2. Lemma: M's eigen vectors must be perpendicular to each other, if the two eigen vectors are distinct
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/131083694-35c57871-fc9e-4a05-b245-d9283fd099da.jpeg" height="400" width="width"/>
    </p>

3. Can show the smaller eigen vector corresponds to **the major axis**, because it's yields the shortest possible vector in the ellipse.
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/131083698-d425b3ec-f5b1-4f3e-b180-851720d344b9.jpeg" height="400" width="width"/>
    <figcaption align="center">caption</figcaption>
    </p>

4. Can also show **the product of an ellipse's two eigen values is det(M)**
<p align="center">
<img src="https://user-images.githubusercontent.com/39393023/131087753-e5367026-f4f3-43fd-929d-f6765f6ed34c.jpeg" height="400" width="width"/>
</p>


## Misc
1. Bhattacharya distance: better than Mahalanobis Distance (whose standard deviation is the same.)
    = ```-ln(bhattacharya_distance)```
2. Bhattacharya Coefficient: 
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/124863635-4dd1f700-df6c-11eb-8ebb-7cc36d24a536.jpeg" height="400" width="width"/>
    <figcaption align="center">Bhattacharya Coefficient is the sum of square root of element-wise product, and is the cosine</figcaption>
    </p>
