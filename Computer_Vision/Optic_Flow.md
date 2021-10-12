## Motion Estimation Across Multiple Frames
1. Feature Based 
    - When motion is big and easy to capture

2. Direct, Dense Methods: on pixel level, for smooth motions. 
    - Motion Field is motions in the Physical World 
    - Optic Flow: find pixel correspondences, Assumption1: **Same Color**, Assumption 2: **nearby pixels**

3. Now ppl like to get features for long range, and dense methods (gradient) for short term motion estimation

4. Optic Flow: 
    1. Brightness Constancy: **Assumption3: small motion**. Therefore, we have the **same gradient at one pixel,** ```Ix(t+1) = Ix(t)```. Also, the same pixel will traverse to a nearby one, ```I(x+u, y+v, t+1)```
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/136819777-d5f3aed1-2f78-462c-a8f0-b0852850feae.jpeg" height="500" width="width"/>
        </p>

    2. Aperture Problem: we can only determine the component along the image gradient direction
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/136819781-422c4b96-42b4-4555-bc9a-09167617fa08.jpeg" height="200" width="width"/>
        </p>

    3. To solve this problem, one way is to minimize an error term. It's called "smooth optic flow"
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/136820110-13113574-4749-4a11-bb76-11d9c17aeec4.jpeg" height="500" width="width"/>
        </p>
