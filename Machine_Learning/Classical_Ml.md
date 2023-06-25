========================================================================
## Curriculum 
========================================================================
- Projects

    Build a spam filter
    Classify images of flowers
    Predict the price of a house
    Recommend products to users
- Online courses:

    Machine Learning for Absolute Beginners by Andrew Ng
    Stanford's Introduction to Machine Learning course
    Coursera's Machine Learning course


This is just a suggested curriculum, and you may need to adjust it based on your own interests and goals. It is important to note that machine learning is a complex field, and it takes time and effort to learn. Be patient and persistent, and you will eventually succeed.
## SVM
1. Linear SVM [material](https://zhuanlan.zhihu.com/p/49331510)
    1. hard margin
        - goal
            <p align="center">
            <img src="https://user-images.githubusercontent.com/77752418/155204512-f54009cb-78b1-4fe7-a40b-b626f73b7f5c.jpg" height="400" width="width"/>
            <figcaption align="center">caption</figcaption>
            </p>

        - goal
            <p align="center">
            <img src="https://user-images.githubusercontent.com/77752418/155204517-bc9f0e85-079a-4fea-bbc9-b85f342f8e55.jpg" height="400" width="width"/>
            <figcaption align="center">caption</figcaption>
            </p>

    2. Soft margin: adding penalization on the number of "inliers" to cost function 
        <p align="center">
        <img src="https://pic2.zhimg.com/80/v2-0158c66b03d9c551fcd0df0e27babcf9_1440w.jpg" height="300" width="width"/>
        </p>
        - the new cost function
            <p align="center">
            <img src="https://user-images.githubusercontent.com/77752418/155202628-6e1c1c13-224a-42ab-9fa0-19ba0207ac9b.svg" height="70" width="width"/>
            </p>
        
2. Non linear SVM [material](https://zhuanlan.zhihu.com/p/49331510): 
    - Motivation
        1. the decision boundary the kernal shape. 
        2. Convert the input space to higher order feature space, easier to classify
            <p align="center">
            <img src="https://user-images.githubusercontent.com/77752418/155209415-164284c1-cd6b-4b42-ae96-ba3886daccc5.jpg" height="300" width="width"/>
            </p>

            <p align="center">
            <img src="https://user-images.githubusercontent.com/77752418/155207306-130d94c4-98f9-4d91-8a8a-3d85beeacb8f.jpg" height="200" width="width"/>
            </p>
        3. So equivalently, plugging into the duality goal, we may have lesser computation to do by combining the conversion with the multiplication
            <p align="center">
            <img src="https://user-images.githubusercontent.com/77752418/155211708-1207ca25-17e3-4b66-812c-39297bc82995.jpg" height="500" width="width"/>
            </p>

    - example kernel funcs
        <p align="center">
        <img src="https://user-images.githubusercontent.com/77752418/155207299-bd01e97a-7924-4513-ac91-8fa84cdae6eb.jpg" height="400" width="width"/>
        </p>
    - [kernal trick](https://zhuanlan.zhihu.com/p/32561949)

3. Multiclass classification, for K classes, [explaination](http://kubicode.me/2015/08/30/Machine%20Learning/Multiclass-Classification/)
    1. OVO (one versus one): K(k-1)/2 classes are generated, then you gather votes from each comparison. 
        - say A,B, A,C, A,D, B,C, B,D; C,D; if it's D, then we rely on: clear decision boundary with the Ds, 3 votes
        - Then the best scenario is A wins AB, AC, so 2 votes. 
        - Disadvantage: say each class has n samples, even though C(k,2), n*k(k-1) data samples, not like magnitudes more. But prediction time is longer
    2. OVR (one versus rest), k classes, so run 4 times: is A? is B? is C? is D?  
        - bias is if you have many classes, then in training you see a lot more negatives than positives. 
        - in total, 4*k*n data points.

========================================================================
## Recommendation System 
========================================================================
1. Thomson Sampling 
2. Collaborative Filtering
    - User - User
    - How does 

3. Project Ideas:
    - If there's an "ingredient dictionary"? 
    - Make sure you have a "large" enough base to recommend. Mysql


========================================================================
## Reinforcement Learning 
========================================================================

- Resource: 
    - 动手写RL, 教程。https://datamachines.xyz/the-hands-on-reinforcement-learning-course-page/ 
    - 中文： https://hrl.boyuai.com/chapter/1/%E5%88%9D%E6%8E%A2%E5%BC%BA%E5%8C%96%E5%AD%A6%E4%B9%A0

- Why useless
    - Still a lot of $$ flows to game
    - Robot Folding clothes, Opening Door, still seems to be far??
        - Continuous action space: 10^9. More complicated than RL applied in a game. Which has clear actions.
        - There's RL mechanism that solves door (2021)
        - 80% of AI research output is to perform one specific task.
        - Tuning, and tuning, until it solves more instances of this problem
    - AI is probably over-hyped
        - Production Reinforcement learning models?
        - does incremental learning and “lifelong learning”?

