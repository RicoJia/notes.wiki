========================================================================
## Basics
========================================================================
1. ```factorial(0) = 1```
2. ```0^0=1```
3. Evaluating polynomials: 
    - Qin Jiu Shao (horner's):```((x+1)*x+2)*3 + ...```  minimizes number of multiplication. Addition is a lot faster than multiplication.
    - Estrin's Scheme.  
    ```(1+x) + (2+bx)*x^2 + (5+cv)*x^4 ...```, can be parallelized, like divide and conquer

4. Distance bw two parallel lines: ```W^Tx + b1 = 0```, ```W^Tx + b2 = 0```, distance = ```(b2-b1)/||w||```
    ```
    wT x1 = b1
    wT x2 = b2
    projection on normal vector, w: w(x1 - x2)/||w|| = (b1-b2)/||w||
    ```

5. In numerically stable sigmoid: 
    ```
    1/(1+exp(-x)) # works with x -> +inf, so it goes to 1, but when x-> -inf, it should go to zero, it may overflow and x -> 1. 
    ```
    - sol: 
    ```
    exp(x)/(1+exp(x)) for x<0
    ```

========================================================================
## Basic Calculus
========================================================================
## Direvatives
1. Gradient of vectors
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/123293488-a53a8680-d4d9-11eb-98ea-3eb46f9c4da7.jpeg" height="100" width="width"/>
    </p>

    - Look at them element-wise, proof is [here](https://math.stackexchange.com/questions/496060/gradient-of-a-dot-product), and [here](https://www.zhihu.com/question/58312854)
    - In many cases ```AT = A``` 
    - Is gradient always the steepest descent? Yes. But we need to be clear about the function. Because for ```x+y=1``` in a 3d space, this is a vertical plane, and its gradient (1,1) is never really achievable 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/143504958-e0fb69b7-3717-49c6-a29d-2a3802500783.jpeg" height="300" width="width"/>
        </p>

2. Gateux Direvative
    - Gateux Direvative, aka directional direvative.
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/123289503-25f78380-d4d6-11eb-893e-d0ab8c7d5373.JPEG" height="300" width="width"/>
        <figcaption align="center">Small Perterbation with epsilon - Directional Direvative</figcaption>
        </p>

    - examples.
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/123289505-26901a00-d4d6-11eb-8c55-cec466481285.JPEG" height="200" width="width"/>
        </p>

    - Differentiability **doesn't always match the derivative**
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/123289508-2728b080-d4d6-11eb-820b-e4712281664d.JPEG" height="300" width="width"/>
        <figcaption align="center">Differentiability != The existence of directional Derivative</figcaption>
        </p>

3. Scaler - Vector, Vector - Vector, Matrix - Vector
    - [Reference](https://blog.csdn.net/daaikuaichuan/article/details/80620518)
    - Vector - Vector, row/ cln vectors matter! 
        1. Definition
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/161460782-5f41a824-89c7-43ae-8e39-bb26607cdf7e.jpg""" height="400" width="width"/>
            </p>

        2. Key rules 
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/161460784-836e8668-6caf-4593-b2ca-943ccfee38d1.jpg""" height="300" width="width"/>
            </p>

        3. Examples 
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/161460785-ca6d9219-6165-4634-97e5-a9af7d5384bc.jpg""" height="400" width="width"/>
            </p>

========================================================================
## Linear Algebra
========================================================================
1. [Good Linear Algebra Book](https://textbooks.math.gatech.edu/ila/overview.html)
    - Differentiate Scalar w.r.t Vector:
        - Case 1
            $$
            f(x) = Ax = [A_0x_0 + A_1x_1...]
            \\
            \frac{\partial(f(x))}{\partial(x)} = [A_0 | A_1 ...]  = A
            $$
        - Case 2
            $$
            f(x) = x^TA = [x^TA_0 | x^TA_1 ...] = [x^TA_0, x^TA_1 ...]
            \\
            \frac{\partial(f(x))}{\partial(x)} = 
            \begin{bmatrix}
            a_{0,0} & a_{1,0} ... \\
            a_{0,1} & a_{1,1} ... \\
            ...
            \end{bmatrix}
            = A^T
            $$
        - Case 3:
            $$
            f(x) = x^TAx = x_0(a_{00}x_0 + a_{01}x_1 ...) + x_1(a_{10}x_0 + a_{11}x_1 + ...) 
            \\
            = x_0(a_{00}x_0 + a_{01}x_1 + ... a_{10}x_1 + a_{20}x_2 ...) + ...
            \\
            \frac{\partial(f(x))}{\partial(x)} = [\sum_j a_{j0}x_j | \sum_j a_{j1}x_1] + [\sum_i a_{0i}x_i | \sum_i a_{1i}x_i]
            = A^Tx + Ax
            $$

2. Condition Number
    - Definition: largest / smallest eigen value.
        $$
        c = \frac{\lambda_{max}}{\lambda_{min}}
        $$
    - When one eigen value is 0, we have a singular matrix.
    - Example of poorly conditioned matrix Assume we have A being nearly singular
        $$
        A = \begin{bmatrix}
        2, 2.01,\\
        2, 2.00
        \end{bmatrix}
        $$
        - Then, $Ax=b$ could have very unstable $x$, where small changes in $b$ would result in huge changes in b.
        - There're errors in modern computers. So that's bad. You can find this in Gauss Newton method.
    - For an ill-conditioned matrix, its eigen ellipsoid is very flat.

3. Cross product can be written as matrix multiplication
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/137356633-dd7bf5e5-46cb-415c-8042-76260e723b8b.JPEG" height="400" width="width"/>
    </p>

4. Hessian Matrix is the quadratic matrix Q in ```P^T Q P```

5. Cholesky factorial to solve eqns 
    - [algorithm](https://www.mathworks.com/help/dsp/ref/choleskysolver.html)
    - [In Eigen](https://github.com/RicoJia/notes/blob/master/examples/c%2B%2B_examples/eigen/eigen_example.cpp)

6. ```(AB)^-1 = B^-1 * A^-1```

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

========================================================================
## Optimization
========================================================================
1. Lagrange Multiplier
    - Goal: maximizea $f(x,y)$, where$xy+1$, given constraint $g(x,y)=c$, where $x^2+y^2=1$
    - Geometric Intuition: the value of ```f(x,y)``` and the constraint **it must stay on** are tangent to each other. That is, a small perturbation along the constraint curve will not cause change in the value function, hence a potential extrema is achieved.
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/122949585-670a5f00-d341-11eb-8cd1-9055c7238239.png" height="400" width="width"/>
    </p>

    - So this is equivalent to: $L=f(x)-\lambda g(x)$, and get $[\frac{\partial{L}}{\partial{x}}, \frac{\partial{L}}{\partial{\lambda}}] = 0$

    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/122791945-509bcf00-d27f-11eb-8904-e0700dc8a7fb.jpeg" height="500" width="width"/>
    <figcaption align="center">Lagrange Multiplier: Finding extremas of function in a given constraint = finding where they're tangent to each other</figcaption>
    </p>

### Convex Optimization
1. convex function and convex set
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/144301859-649a2c21-dfdc-42b0-9398-f3490c5f6b7d.JPEG" height="300" width="width"/>
    </p>

    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/144301861-5fe75d24-8c8a-4952-918a-3f4f77666551.JPEG" height="200" width="width"/>
    </p>


### Least Squares

Least Squares Minimization is a standard approach for computing a set of solutions that minimizes total squared error of an "overdetermined system". An over determined system where you have more equations than unknown variables:
    $$
    2x + 3y = 26
    x + y = 10
    x - y =2
    $$
- Write the system of equations in 
    $$
    A=\begin{bmatrix}
    2, 3, \\
    1, 1 \\
    1, -1
    \end{bmatrix}
    \\
    x - [x,y]
    \\
    b = [26, 10, 2]
    \\
    Ax = b
    $$
- Solve the problems using
    $$
    argmin(|Ax-b|^2)
    \\
    x^TA^TAx - 2(Ax)^Tb + b^Tb
    \\
    x = (A^TA)^{-1} A^Tb
    $$


6. Advantages vs Disadvantages:
    - Advantages: native solution to linear cost function $|Ax-b|^2$
    - Disadvantages: In large dataset, getting $A^TA$ is very expensive. Also, when there's new data coming, you can apply regularization on gradient descent easily.

### Gradient Based Optimization
Problem formulation: for Gradient descent, the problem is minimization of the least squares problem: $|F(x)|^2$. For others, above least squares problem is for the linear case, where $F(x) = Ax-b$.
1. Gradient Descent:
<p align="center">
<img src="https://user-images.githubusercontent.com/39393023/147775428-67281907-f823-46ed-914b-ebcc1bf92f9c.JPEG" height="400" width="width"/>
</p>

- Advantages: easy to compute. For SGD, only one sample in a batch is needed. So it's fast to compute. Also, since the variance between single updates is higher than that of mini-batch gradient, we might be able to jump from one local minima to the global minimum
- Disadvantages: oscillation near local minima. 
    - So, momentum is added to counteract the sudden changes in gradient.

2. Newton-Raphson (solution to non-linear function)
    $$
    f(x) = 0
    \\
    xf'(x_0) + f(x_0) - x_0f'(x_0) = 0
    \\
    x_0 = x_n - f(x_n)/f'(x_n)
    $$
    - This is one of the fastest converging function out there, And we are already adjusting the step size


3. Gauss-Newton (for least squres problem, using Newton's method to get zero derivative)
    $$
    x = argmin(F(x)^2)
    \\ 
    F(x) = f(x_0) + J(x)\Delta x
    \\
    \frac{\partial F(x)^2}{\partial \Delta x} = 2J^TJ \Delta x + 2Jf(x_0)
    \\
    \Delta x = -(J^TJ)^{-1}Jf(x_0), where H = (J^TJ)
    $$
    - Disadvantages:
        - H should be positive definite, but in reality it could be semi-positive definite. So (JTJ)-1 could be unstable.This is to adjust the step size
        - As with LM, GN is sensitive to initial values.
        - Need to calculate Jacobians.

3. LM: add a regularization term to penalize on the absolute value of delta x.
    $$
    \Delta x = argmin(|f(x_0) + J(x_0) \Delta x|^2 + \frac{\mu}{2}(\Delta x)^2)
    \\
    \frac{\partial F}{\partial \Delta x} = 2J(x_0)^TJ\Delta x + 2J^Tf(x_0) + \mu \Delta x
    \\
    \Delta x = -(J^TJ + \mu I)^{-1}J^Tf(x_0)
    $$
    - Initialize $\mu$ to a small positive value. In one iteration
        1. Calculate $J(x_{new})$ after the update $\Delta x$
        1. If the expected change in f w.r.t the new change, `actual improvement of cost / predicted improvement of cost` is within a region, (trust region), we can adjust $\mu$ accordingly. A trust region fo LM, is $\rho = \frac{J(x_{new}) - J(x_0)}{\Delta x^T (J^TJ \Delta x + J^Tr)}$. 
            1. If $\rho \approx 1 $. Then there's good agreement between the model prediction (with jacobians) and actual values. Then Accept $x_{new}$, decrease $\mu$: $\mu = \frac{\mu}{\beta}$
            2. If $\rho$ is smaller but above a threshold, then keep the $\rho$ and accept $x_{new}
            3. If $\rho$ is close to one, or even negative. Reject $x_{new}$, increase $\mu$: $\mu = \mu \beta$
        1. **The trust region is about assessing the agreement between the model and the actual objective function.**

    - Advantage: LM is a lot more robust than GN. Why would regularization work?
        1. When $H \approx J^TJ$ is ill-conditioned, $\mu$ can stablize step size $\mu$
        2. Gradient descent is more robust but slower. Gauss-Newton is more adaptive but more unstable. The larger the $\mu$, the more "gradient descent" like behavior this indicates (that is, we don't have approximation of Hessian using $J^TJ$). It's good when we are far from a minimum. The smaller the $\mu$, then more "Gauss-Newton" like behavior is observed.
    - Disadvantages:
        - $\mu$ - one more parameter to tune. **In Neural Networks**, regularization parameter stays the same

4. Powell's DogLeg: an explicit combo of GN and gradient descent.
    - Steepest descent: $F(x) = 1/2 |r(x)|^2$. So update would be: $\Delta x_{sd} = - \alpha J^T(x) r(x)$
    - GN: $F(x) = 1/2 |r(x_0) + r'(x_0)\Delta x|^2$ so update would be $\Delta x_{gn} = -(J^T(x_0)J(x_0))^{-1}J(x_0)f(x)$
    - Make update
        - If $|\Delta x_{gn}| < \Delta_{gn}$, then $\Delta = |\Delta x_{gn}$
        - If $|\Delta x_{gd}| > \Delta_{sd}$, then $\Delta = \Delta_{gn}
        \frac{\Delta x_{sd}}{|\Delta x_{sd}|}$
        - Otherwise, find $\tau$ such that $||\Delta x_{sd} + \tau(\Delta x_{gn}-\Delta x_{sd})|| = \Delta$, and set $\Delta x = \Delta x_{sd} + \tau(\Delta x_{gn}-\Delta x_{sd})$
    - Good for scenario when Hessian as in computational cost of LM is prohibitive




### When Could Gauss-Newton and LM go crazy
1. when $J^T(x_0)f(x_0) = 0$, GN basically stops. That happens when we have converged, either to a saddle point, or a minimum
2. When $J^T(x_0)J(x_0)$ is singular / near singular, the cost function $F(x_0)$ is likely in flat region, where there are infinitely many gradient directions. In that case, it's ill-conditioned (see the condition number section)

### Program
1. ```np.polyfit``` is better than ```scipy.curve_fit(non-linear, LM)```

2. ```scipy.learn.leastsquares``` can do pretty much any levenberg-marquardt optimization. [see code](https://mmas.github.io/least-squares-fitting-numpy-scipy)
    - inside it has linear and non-linear solvers
    - Note that you return residual rather than the square itself. x is (1,n) array, residual is (1,m) array
    - ```result = least_squares(FixtureCalibration.cost_func, pose, method = "trf", verbose = 2, max_nfev=30, ftol=1e-8, args=(marker_id, imgs_proj, all_detected_corners, self.camera_matrix, self.marker_size_m, P_origin_cam_dict))```
========================================================================
## PCA, SVD
========================================================================
1. SVD 
    1. predecessor to PCA. In recommendation systems, SVD was used a lit. **can be used to reduce dimensions**
    2. Eigen value decomposition. ```mx1``` vector can be represented in the eigen space of ```A```
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/149803784-e9f43f1c-1df7-416c-a92f-bf8829aadd65.JPEG""" height="600" width="width"/>
        </p>
    
    3. Singular Value Decomposition: For a ```mxn``` matrix A with ```rank(A) = k```, first we can get the distinct ```nx1``` eigenvectors of ```A'A```, ```V```. Then, we can get an orthogonal set of ```mx1``` vectors, ```U```
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/149803789-4dfe2b5f-3da5-4d90-ba05-ec39f0d3ba0e.JPEG""" height="600" width="width"/>
        </p>

    4. Then we complete an orthogonal basis of ```mxm``` with ```V```, and an orthogonal basis of ```nxn``` with ```U```. Nice thing about SVD is: for a ```nx1``` vector x, ```Ax``` can be calculated equivalently with a ```kx1``` vector, so that's **data compression**
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/149803793-206b1609-26da-41bf-aab2-7f53a6cb87d2.JPEG""" height="600" width="width"/>
        </p>

    5. Do we need to calculate ```u=Av``` everytime? No, turns out ```u``` is the eigenspace + nullspace of ```AA'```
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/149812522-68f9c2f9-8fa6-402e-87c3-e59dd28d527c.jpeg""" height="400" width="width"/>
        </p>

========================================================================
## Lee Algebra 
========================================================================
1. [Lee Algebra](https://jiangren.work/2019/08/09/SLAM%E5%9F%BA%E7%A1%803-%E6%9D%8E%E7%BE%A4%E5%92%8C%E6%9D%8E%E4%BB%A3%E6%95%B0/)
    - Theory 
        - [Nice Intro](https://tianchi.aliyun.com/forum/postDetail?postId=77415)
        - [Rotation Matrix Derivative](https://xiaotaoguo.com/p/lee-algebra-derivative-examples/)

2. Basic Properties: 凤姐咬你（封闭，结合律 a+(b+c), 幺元（Identity), 逆
    - 4 ways to represent rotation: 
        1. Rotation matrix (not closed for addition)
        2. Lie Algebra (李代数), unit vector space of rotation axes 
        3. Quaternion
        4. Euler angles
            - Gimbal lock: rotation in 3D space can be represented in the frames of 3 gimbals. But when the three gimbals are on the same planes, rotations in only 2 dimensions can be represented. 
                <p align="center">
                <img src="https://around-the-corner.typepad.com/.a/6a0163057a21c8970d017743e0b713970d-pi""" height="300" width="width"/>
                </p>

    - Inverse: ```R*R^T = I```

3. Derivative of R 

    1. hat operator and skew symmetric matrices
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/159138299-4e966c76-c0b1-4d1f-b2e4-394e74ca0d03.jpg""" height="200" width="width"/>
        </p>

    2. R can be represented as ```exp(W^ t)```, which is a Lie group (李群, smooth because of t)
        - ```R'R^T``` is skew symmetric, if ```R``` has ```theta```
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/159138300-d4dfcd49-cbb7-4ade-948c-ccd3621560cf.jpg""" height="300" width="width"/>
            </p>

        - so ```R(theta) = exp(W^ theta)```, 注：t below should be ```theta```
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/159138301-42238c2c-9552-4c6d-aea7-df6d3c949136.jpg""" height="400" width="width"/>
            </p>

    3. ```d[exp(W^ theta)]/dt = W^*exp(W^ theta)```
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/159138302-4a40c9a0-8fbd-4111-9f6c-974073e1d165.jpg""" height="300" width="width"/>
        </p>

    4. Rodrigues formula, represent ```exp(W^ theta)``` using theta and ```W^```
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/159138303-116631b1-167c-4a22-8355-a8ab364edfaf.jpg""" height="400" width="width"/>
        </p>

        - Using these properties
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/159138305-c035eaed-955b-44e5-b3c2-8e982256a993.jpg""" height="200" width="width"/>
            </p>

        - Derivative of R: ```phi = ln(R)```

4. ```T```'s representation: SE(3), where ```ksi``` is ```[p1, p2, p3, theta1, theta2, theta3]```
    - T can be represented as matrix exp, too. **matrix exponential**: ```exp(A) = sum(1/factorial(n) * A^n)```
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/159140785-8994396e-9d3a-4b63-93f2-47ad71255589.jpg""" height="300" width="width"/>
        </p>

    - Proof: write it out
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/159140786-251a586f-080e-4f87-9f0e-babc207a8b53.jpg""" height="500" width="width"/>
        </p>

    - using the same properties (note ```phi``` is ```w``` above), you can prove it
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/159140787-a9b71a6c-5b0d-4955-bbba-627c6270adf1.jpg""" height="200" width="width"/>
        </p>

========================================================================
## Probablity Theory  
========================================================================
1. Any single variate Gaussian Distribution can be written as a form of ```Z ~ N(0,1)``` (aka standard Gaussian Distribution). And this means **we can use the relative distance: sigma to represent a value in its distribution**
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/161452937-9fb50191-65e4-45e0-9b4d-e3c11b475086.jpg""" height="400" width="width"/>
    </p>

2. Standard Multivariate Distribution: IID (Independent & identically distributed) distribution ```Z = [z1, z2 ... zn]``` is ```N(0, I)``` 
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/161452939-0f37413c-8790-44de-bc9b-6164b6d79c08.jpg""" height="400" width="width"/>
    </p>

3. Arbitrary Multivariate Distribution. ```X = [x1, x2 ... xn]```, they are not necessarily independent to each other. But we have theorem: **any X has a full-rank matrix B that can make Z = B^-1 * X**. So we can write out the PDF of ```Z```. Also, we know the covariance of ```X``` is the same as that of ```Z```
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/161452940-b5c54cbc-4cb3-49d8-a585-a92910de6664.jpg""" height="600" width="width"/>
    </p>

4. Then thru cdf, we can replace ```z``` with ```x```, and write out pdf of ```x```.
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/161452943-f7db858e-db90-412b-a252-3e80ccf90fd5.jpg""" height="600" width="width"/>
    </p>


========================================================================
## Misc
========================================================================
1. Bhattacharya distance: better than Mahalanobis Distance (whose standard deviation is the same.)
    = ```-ln(bhattacharya_distance)```
2. Bhattacharya Coefficient: 
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/124863635-4dd1f700-df6c-11eb-8ebb-7cc36d24a536.jpeg" height="400" width="width"/>
    <figcaption align="center">Bhattacharya Coefficient is the sum of square root of element-wise product, and is the cosine</figcaption>
    </p>
