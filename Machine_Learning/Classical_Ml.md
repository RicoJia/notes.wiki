
## SVM
1. Linear SVM [material](https://zhuanlan.zhihu.com/p/49331510)
2. Non linear SVM [material](https://zhuanlan.zhihu.com/p/49331510): the decision boundary the kernal shape
    - kernel function
    - [kernal trick](https://zhuanlan.zhihu.com/p/32561949)
3. Multiclass classification, for K classes, [explaination](http://kubicode.me/2015/08/30/Machine%20Learning/Multiclass-Classification/)
    1. OVO (one versus one): K(k-1)/2 classes are generated, then you gather votes from each comparison. 
        - say A,B, A,C, A,D, B,C, B,D; C,D; if it's D, then we rely on: clear decision boundary with the Ds, 3 votes
        - Then the best scenario is A wins AB, AC, so 2 votes. 
        - Disadvantage: say each class has n samples, even though C(k,2), n*k(k-1) data samples, not like magnitudes more. But prediction time is longer
    2. OVR (one versus rest), k classes, so run 4 times: is A? is B? is C? is D?  
        - bias is if you have many classes, then in training you see a lot more negatives than positives. 
        - in total, 4*k*n data points.

