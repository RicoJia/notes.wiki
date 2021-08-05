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

## Misc
1. Bhattacharya distance: better than Mahalanobis Distance (whose standard deviation is the same.)
    = ```-ln(bhattacharya_distance)```
2. Bhattacharya Coefficient: 
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/124863635-4dd1f700-df6c-11eb-8ebb-7cc36d24a536.jpeg" height="400" width="width"/>
    <figcaption align="center">Bhattacharya Coefficient is the sum of square root of element-wise product, and is the cosine</figcaption>
    </p>
