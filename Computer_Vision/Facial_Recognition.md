## Basic Modeling
1. Discriminative Model: 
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

    - Generative Model is purely probablistic, came from a time when computers are sparse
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
