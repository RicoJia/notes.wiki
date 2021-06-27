## Tracking
1. Challenges with optical flow: 
    1. Hard to compute somewhere? 
    2. Sometimes the object might be moving fast. So we need to use dynamics to make predictions. 
    3. Occlusion
    4. Errors may drift

3. General Method
    1. Shi-Tomasi Tracking: "track the good features", find their displacements. (good for small displacements) TODO.
    2. Use ransac to find points globally that might be good candidates, then use Sift descriptors (To tell if a point is a good match) 
    3. Tracking with dynamics model. Use the model to **predict** where the thing might be on the next frame. That will restrict the search, and will reduce noise due to trajectory smoothness. 
        1. get a estimate of the velocity, accleration
        2. Predict. 

4. Tracking as inference (based on evidence and reasoning) 
    - hidden state x_t, estimate state: y_t. 
    - old belief (prior), new belief (posterior)
    - goal: estimate the probability distribution of ```x_t```
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/123528864-fb592680-d69f-11eb-8a8b-f1a077c8f2ec.JPEG" height="100" width="width"/>
        <figcaption align="center">caption</figcaption>
        </p>
    - Assumptions
        Markovian Assumptions on prediction and states (HMM): only the immediate past matters 
![IMG_0086](https://user-images.githubusercontent.com/39393023/123528865-fbf1bd00-d69f-11eb-8da9-779989aa713a.JPEG)
![IMG_0087](https://user-images.githubusercontent.com/39393023/123528866-fc8a5380-d69f-11eb-9a46-c4c9ef042b49.JPEG)

    - Steps
