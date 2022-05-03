========================================================================
## Forward Kinodynamics
========================================================================
1. Roll-Pitch-Yaw are euler angles (Tait-Bryan). 2 orders: 
    - XYZ (x pointing forward, mobile vehicle)
    - ZYX (z pointing forward, gripper)

2. Angular Velocity ```R_dot = w x R```
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/143315025-4a60f5ba-b03b-40be-a919-58d3774ef734.JPEG" height="400" width="width"/>
    </p>
    
    - The write them in a group: 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/143718806-847d20da-0b85-467c-9887-dd6137c81216.png" height="100" width="width"/>
        </p>

3. Another way to prove ```R_dot = w x R``` due to rotation is from rodrigue's formula, ```R = e^(w theta)```. Notice the use of skew-matrix
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/143374609-3076ce2b-f79a-4c96-b69a-59eb71ea00f5.jpeg" height="400" width="width"/>
    </p>

4. Additive rule of angular velocity: when two frames are rotating at the same time, the angular velocity at each moment is the sum
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/143374823-df39a680-0bfb-4869-a94d-347910034cf2.jpeg" height="400" width="width"/>
    </p>

5. DH parameters: rotation around x (```alpha```), distance along x (```ai```), distance along z (```di```), rotation around z (```theta```)
    1. E.g, PUMA 560
        <p align="center">
        <img src="https://i.stack.imgur.com/4IZ4x.png" height="400" width="width"/>
        </p>
    
    2. DH formula: rotate z -> translate along z -> translate along x -> rotate x
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/143793317-b85eb5e4-8e7e-4bc7-a7b9-352092bf6fdf.jpeg" height="150" width="width"/>
        </p>
        
    3. Finally, it's 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/143793302-940fe7e5-4849-4979-bd12-dcb1f4d79ace.png" height="150" width="width"/>
        </p>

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
    - Accuracy: errors don't add up 
    - cheap 
    - Torque is good for slow speed
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/143316537-3c5d8111-7dad-411a-86eb-ee3bb3721cf1.png" height="400" width="width"/>
        </p>
    - has "detent torque", will hold things in place 
    - Only the shaft bearing will wear out

5. Disadvantages: 
    - torque will plummet as speed goes up 
    - need to overcome detent torque, which draws a lot of current
    - Can be noisy 
    - Cannot accelerate very rapidly 

### Sensors 
1. torque sensor: there are two types: using "serial elastic actuator" (联动轴) and emasure angular differences, or measure strain with resistive strain gauge
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/166487015-78e6c9d1-7c73-44eb-8820-91e65d115d85.jpg""" height="500" width="width"/>
    </p>
    


