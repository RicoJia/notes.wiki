
========================================================================
## Important Methods
========================================================================
### Minibatch vs Batches
A huge batch could take a lot of time to evaluate for gradient descent. Instead, if data is independent enough, we can break a huge batch of training data into smaller batches so each update from a minibactch could help parameter convergence faster (mini-batch). 

Another alternative is to have batch size being one (stochastic gradient descent). SGD is more noisy because a single update's gradient could be farther away from its true value, but updates are faster. Minibatches are always used for more stability. Usually minibatch sizes are `[64, 512]`

### Cost Functions: 
1. Mean Squared Error $\frac{1}{n} \sum(y_i-\hat{y}_i)^2$
    - Disadvantages:
        - Sensitive to outliers with larger errors due to the squaring (especially compared to MAE)
        - If errors are non-gaussian, this is probably not robust either.

2. Mean Absolute Error $\frac{1}{n} \sum(y_i-\hat{y}_i)$
    - Advantages:
        - Less sensitive to outliers
    - DisadvantagesL
        - Not differentiable at 0, which could be problematic, especially jacobians are near zero

3. Cross Entropy Loss (Log Loss): $-\frac{1}{n} \sum (y_ilog(\hat{y}_i) + (1-y^i)log(1-\hat{y}_i))$
    - Advantages:
        - Good for classification problems.
        - Suitable for probablistic Interpretation, and penalizes wrong confident predictions heavily
    - Disadvantages:
        - when $y^i$ is (0,1). And the closer it is to the bounds, the loss would be larger

4. Hinge Loss: $\frac{1}{n} \sum max(0, 1-y_i\hat{y}_i)$
    - Mostly used in SVM training, not working well with probablistic estimations

5. Huber Loss
    $$
    \frac{1}{2} (y_i - \hat{y}_i)^2, \text{for} |y_i - \hat{y}_i| < \delta
    \\
    \delta |y_i - \hat{y}_i| - \frac{1}{2} \delta^2, \text{otherwise}
    $$
    - Advantages:
        - it's continuous and differentiable
        - Combines MAE and MSE.
    - Requires tuning $\delta$

### Activation Functions
Early papers found out that ReLu is always faster than Sigmoid because of its larger derivatives, and non-zero derivatives at positive regions. 

However, now with more tricks like batch normalization, 

1. ReLu: `y=max(0, x)`, at `x=0` it's technically non-differentiable. But we can still fake it simply: `y' = 0 or 1`  
    <p align="center">
    <img src="https://github.com/RicoJia/The-Dream-Robot/assets/39393023/d34a1631-c183-4a2e-b5f3-6bedc24b12a3" height="300" width="width"/>
    <figcaption align="center">ReLu</figcaption>
    </p>
    - Advantages:
        - This helps avoid diminishing derivatives? because large values have derivative being 1.
        - Computational efficiency. Easy to compute. 
        - It outputs zero on negative values, which makes forward pass compute less, as well as the backward pass
        - Because fewer neurons have non-zero outputs, the less "sensitive" the system is to smaller changes in inputs. Making it a form of regulation. (See the regularization section) 
    - Disadvantages:
        - Exploding gradients: gradient can become large (because TODO?)
        - Dead neurons: neurons may not be activated if their weights make the output negative values.
        - Unbounded outputs

2. tanh: $\frac{2}{1+e^{-2x}}-1$
        <p align="center">
        <img src="https://github.com/RicoJia/The-Dream-Robot/assets/39393023/22e4e9f7-8a9e-4e3c-9601-4f778281975c" height="300" width="width"/>
        <figcaption align="center">tanh</figcaption>
        </p>
    - Advantages:
        - tanh starts from -1 to 1, so if we want negative values in output, go for tanh
        - compared to sigmoid, its derivative in `[-1, 1]` has a larger range, which could help with the learning process.
    - Disadvantages:
        - For large and small values, gradients are zero (vanishing gradient problem)
        - Could be moderately expensive to train (with exponentials)

3. sigmoid
    <p align="center">
    <img src="https://github.com/RicoJia/The-Dream-Robot/assets/39393023/c552631a-861f-4c9b-a6b4-615130f53dab" height="300" width="width"/>
    <figcaption align="center">sigmoid</figcaption>
    </p>
    - Advantages:
    - Disadvantages:
        - For large and small values, gradients are zero (vanishing gradient problem)
            - Its max is 0.25. This could be a huge disadvantage given that nowadays with more layers, this gradient diminishes fast
        - Could be moderately expensive to train (with exponentials)

### Exploding Derivatives && Vanishing Gradients
- **When you have VERY DEEP NETWORKS,** your gradients will grow exponentially large or small. 
 initialized poorly, or learning rates are too high
    - Initialization Alternatives: Xavier and He. 
        - Xavier initialization: for sigmoid or tanh
        - He initialization: this preseves a variance of $2/n$ in its weights, which is impirically good for ReLu
    - Gradient Clipping
    - Normalization Layers: use batch normalization or layer normalization
        - layer normalization:
        - Batch Normalization: TODO

- A really helpful way to debug a network is to implement gradient check. ONLY TO CHECK!!
    1. Do a forward and backward pass. Get gradient $d = \frac{\partial J}{\partial w}$, and total cost $J$
    2. perturb 1 parameter $W^L_i$ by $\epsilon$. forward pass, get the cost J'.
    3. Calculate gradient: $d' = (J-J')/ \epsilon$. 
        $$
        \frac{|d-d'|}{|d| + |d'|}
        $$
        - If gradient is $ < 10^{-7}$, great! If smaller than $10^{-3}$, bad
    4. Note:
        - Run again after some training, because initialization might randomly yield good results there
        - Need to add regularization terms here
        - Doesn't work with Drop out


### Training Set Up 
- Normalize data. Shift the mean, and even the variance?? If your input data comes from very different sources, doing min-max could be helpful.

========================================================================
## Convolutional Neural Network
========================================================================
1. Filters (aka kernels): "Pattern Detectors". Each filter is a small matrix, which you can drag along an image and multiply pixel values with (convolution). They can detect edges, corners, and later, parts of dogs. 
    <p align="center">
    <img src="https://github.com/RicoJia/The-Dream-Robot/assets/39393023/2f7cb993-50d7-40f2-bd21-9f5b168722f9" height="400" width="width"/>
    <figcaption align="center">Filter</figcaption>
    </p>
    

2. Difference with convolution in signal processing: in signal processing, we need to reverse the filter horizontally and vertically. Why?
    $$
    1,2
    \\
    3,4
    \\
    =>
    \\
    4,3
    \\
    2,1
    $$
- In 1D signal processing, a causal system could have an impulse response [1,2,3]. If we now send an impulse, which is `[1,0,0]` at `[t1, t2, t3]`, we expect to see [1,2,3], but to represent that in a sliding window "[0, 0, 1]"  (flipped in time) so at t1 we get 1, t2 we get 2, t3 we get 3. This is the causality consistency, or "the correctness of sequence of outputs"
- For feature detection, we don't need to flip the kernel. Consider we want to detect a 1D slope [1,0]. Say we have a slope: `[3,2,1,0]`. If we flip the kernel, we will get negative responses! So, no need to flip the kernel for CNN. It's actually called "cross-correlation"

- Padding: 
    - Why padding?
        - Keeps info at the borders. Information at the borders will be washed away too quickly
        - Allows us to design deeper neural networks, Otherwise the inputs will diminish
    - The image above is zero padding. But there are also three types of padding:
        - 'valid' : no padding at all.
            ```
            [1, 2, 3]
            [1, 1, 1]
            => [6]
            ```
        - 'same': output is the same as the input
            ```
            [0, 1, 2, 3, 0]
            [1, 1, 1]
                [1, 1, 1]
                    [1, 1, 1]
            => [3, 6, 5]
            ```
        - 'full', Pads even more zeros, so each pixel in input touches the kernel same number of times
            ```
            [0, 0, 1, 2, 3, 0, 0]
            [1, 1, 1]
               [1, 1, 1]
                  [1, 1, 1]
                     [1, 1, 1]
                        [1, 1, 1]
            => [1, 3, 6, 5, 3]
            ```
    - $\frac{n + 2p - k}{s} + 1$, where n is input size, k is kernel size, k is kernel size.

2. Max pooling: get the max within a window, to retain the most salient feature. Move the kernel to the right and to the left by stride after 1 operation. Given 
    ```
    1  3  2  4
    5  6  7  8
    9  2  3  1
    4  0  1  5
    ```
 For a 2x2 window, with stride = 2, we get
    ```
    6, 8,
    9, 5
    ```

2. Convolutional Neural nets were invented by Yann Lecun in 1990. Each convolution layer has multiple filters. For RGB values, there are 3 channels: -> 4 output channels? Each output channel is a feature map. So if we need 3 kernels for each output channel, there'd be in total 3 x 4 =12 kernels. 
    <p align="center">
    <img src="https://user-images.githubusercontent.com/77752418/168213042-c11b63e7-0207-4fc3-ba41-e804dce06107.gif" height="400" width="width"/>
    </p>
    - 1 Example: say we have an 32x32x1 grayscale image:
        1.  convolutional layer with 2 3x3 filters with stride = 1 with no padding, get 30x30x2 outputs, each output is a feature map -> activation function -> pooling layer of 2x2, stride =1 -> output of 15x15x2
        2. convolutional layer with 4 3x3x2 filters with stride = 1 with padding of 2 (so input and output layer size are the same). Each filter takes in both channel, then convolve with the two input channels, add them, then outputs. So you will get 15x15x4 -> activation function -> pooling layer.
        3. Flattening layer: 15x15x4 -> 900 x1 vector. Note that all channels are flattened into one
        4. Fully connected layer


3. How does back propagation work? I got an example from [Youtube channel far1din](https://www.youtube.com/watch?v=z9hJzduHToc)
Neural Net: example https://github.com/TheIndependentCode/Neural-Network
    - If we expand:
        $$
        y_{11} = x_{11}k_{11} + x_{12}k_{12} + x_{13}k_{13} + ... 
        \\
        y_{12} = x_{12}k_{11} + x_{13}k_{12} + x_{14}k_{13} + ...
        \\
        y_{21} = x_{21}k_{11} + x_{22}k_{12} + x_{23}k_{13} + ...
        $$
    - We need to get $\frac{J}{W}$ and $\frac{J}{X}$. 
        $$
        \frac{J}{x_11} = \frac{J}{y_11}k_11
        \frac{J}{x_12} = \frac{J}{y_11}k_12 + \frac{J}{y_12}k_11
        $$
    - This is equivalent to:
        $$
        y_{11}K + [0, y_12]K + ...
        $$

    - For kernel gradient $\frac{J}{K}$, it's actually cross correlation: $x \ast \frac{\partial J}{\partial y}$
        $$
        \frac{J}{k_{11}} = \frac{J}{y_{11}}x_{11} + \frac{J}{y_{12}}x_{12} + \frac{J}{y_{21}}x_{21} + \frac{J}{y_{22}}x_{22}
        \\
        \frac{J}{k_{12}} = \frac{J}{y_{11}}x_{12} + \frac{J}{y_{12}}x_{13} + \frac{J}{y_{21}}x_{22} + \frac{J}{y_{22}}x_{23}
        $$
    - For bias gradient, there is only 1 bias value per output channel; so, we apply it to all elements of one channel. Its gradient is the sum across all channels:
        $\frac{J}{b}$, it's output gradient $\sum_c \frac{\partial J}{\partial y_c}$
    - For input gradient, $\frac{J}{X}$, it's actually convolution: $k \circledast \frac{\partial J}{\partial y}$
        $$
        \frac{J}{x_{11}} = \frac{J}{y_{11}}k_{11} 
        \frac{J}{x_{12}} = \frac{J}{y_{11}}k_{12} + \frac{J}{y_{12}}k_{11}
        \frac{J}{x_{13}} = \frac{J}{y_{11}}k_{13} + \frac{J}{y_{12}}k_{12} + \frac{J}{y_{12}}k_{11}
        ...
        $$
        - See? This is convolution!

4. how do we handle batches? 
    output: `List(batch, output channel, x, y)`

### Implementation
A small input to a CNN has 4 dimensions: [Batch dimension, input channel, Image Height, Image Width]
```python
a = np.array(
    [
        # Batch dimension
        [
            # input channel
            [
                [-1, 2, 3], 
                [-4, 5, 6], 
                [-7, 8, 9]
            ]         
        
        ]
    ], dtype=np.float32
)
# WE need to convert this into a torch tensor
# Then, we need to enable grad so that the tensor will start accumulating its gradients.
# Quirk 1: from_numpy itself does NOT create a copy of a. 
torch.from_numpy(a).requires_grad_(True)
```

========================================================================
## Alex Net
========================================================================
[Impl](https://github.com/dansuh17/alexnet-pytorch/blob/d0c1b1c52296ffcbecfbf5b17e1d1685b4ca6744/model.py#L40) 

### Architecture
1. Convolution Layer
2. Relu: 
    - Learns non-linearity in features
    - Feature Scaling: ensuring negative values do not pass thru. Reducing multiplications