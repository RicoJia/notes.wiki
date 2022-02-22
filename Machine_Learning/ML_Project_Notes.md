1. ReID: eventually "suggest" with confidence. 
    1. make some recordings, even using bag labeller
    2. how to split the training and testing data? maybe cross validation? mismatches during learning, well... right now we start evaluating once there's at least one sample under that track id.
    3. Classifier: 
        - nit: 
            - when do mismatches happen? 
                - misclassification (svm)
                    - tyr ovr
                - camera view is faulty 
                    - (could there be a swap?)
                    - camera view captures part of the figure
                - camera view is not complete and it happens to look similar
                - Dark region case (Filip and I look similar)
