========================================================================
## Forward Kinodynamics
========================================================================
1. Roll-Pitch-Yaw are euler angles (Tait-Bryan). 2 orders: 
    - XYZ (x pointing forward, mobile vehicle)
    - ZYX (z pointing forward, gripper)

========================================================================
## Motor
========================================================================
### General
1. all motors work by magnets being attracted to & propelled from each other. 

### Stepper Motor
1. When one teeth is energized (usually as north), the rotor will come 
2. Can do half stepping by energizing two neighboring teeth. 
3. In a full on motor, 1.8 deg is quite common. With Half stepping, it can be 0.9 deg
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/142719295-b26a61c9-f153-4039-a48c-e4054080b7d8.jpeg" height="600" width="width"/>
    </p>

4. Advantages: 
    - Open loop control, ok precision, good torque, so cheap 

