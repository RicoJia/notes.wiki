========================================================================

## Basics

========================================================================

1. Basic Structure
   - 3 input channels (RGB) -> 4 output channels? Need 3 kernels for each output channel, so in total 3 x 4 =12 kernels. Then add them together
       <p align="center">
       <img src="https://user-images.githubusercontent.com/77752418/168213042-c11b63e7-0207-4fc3-ba41-e804dce06107.gif" height="400" width="width"/>
       </p>
   - PIL (python image format)
   - ref: https://jhui.github.io/2018/02/09/PyTorch-neural-networks/

========================================================================

## Success to a deep learning project

========================================================================

- Topics to learn about, (weathertop)

  - Who invented YOLO? The history
  - what's the core technology? Transformer?
  - Scaling Questions
    - Where does the training take place? Amazon lambda? Sage Maker Ground truth?
    - Apprenticeship learning? Dino v2?
      - No object detection, just segmentation?
    - How to deploy it
      - Docker
      - Amazon S3 to have weights file
      - Apt install using JFrog artifactory?
      - Image: amazon elastic container registry?
  - Project management questions:
    - How much time did you guys have?

- Tools to learn:
  - rqt_image_image_view
  - Make it a systemd service,
  - Gitlab CI
  - Poetry:
    - inv style
    - inv build
