## Features
### General Goal 
1. Features are there to find matching points. 
2. We need: 
    1. Interest points identification 
        - **Precisely repeatable on multiple similar images.**
        - Compact: covers a small area
        - Much fewer features than pixels
    2. a descriptor. **so that each corner, edge is unique!**
        
### Harris Corner Detection

1. The "Summed Square Error" of an image is: 
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/130305721-4fdf6fdc-a2c8-4939-b37c-129ba7254dfa.png" height="300" width="width"/>
    </p>

    - The goal is to find a way to approximate the SSD difference in this small window
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/130270585-d68f36d9-c1bc-47bb-923b-9541428576ee.JPEG" height="300" width="width"/>
    <figcaption align="center"></figcaption>
    </p>

    - window function ```w(x,y)```: in real life simple wondow doesn't work too well, need to weight each pixel using its distance to the center pixel. 

2. The Summed Square Error in Taylor Expansion
<p align="center">
<img src="https://user-images.githubusercontent.com/39393023/130270589-996e4a3a-b822-4ae7-8fd3-c3ae31fcb016.JPEG" height="200" width="width"/>
</p>


3. In 2D, it can be written in Matrix form
<p align="center">
<img src="https://user-images.githubusercontent.com/39393023/130270591-a31978ac-5d4c-40c9-b2f3-d63c641ab78c.JPEG" height="200" width="width"/>
</p>

4. Derivation of each term 
<p align="center">
<img src="https://user-images.githubusercontent.com/39393023/130270593-31d5bed4-785f-4588-b36c-3ceff97fae09.JPEG" height="600" width="width"/>
</p>


