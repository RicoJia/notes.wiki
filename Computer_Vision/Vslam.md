1. RGBD cameras: 
    1. structure light (intel realsense, Microsoft-Kinect v1). So it's still stereo vision, but instead of passively receiving light, you project light using a projector. Then, you receive the light, get its image coord, do the subtraction, then you get the depth of the object. Of course, they usually generate light stripes so they can be easily identified
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/137447842-f9524c95-1efb-4d20-979f-7ef5011331db.png" height="400" width="width"/>
        </p>

        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/137447835-f8a32f71-6bde-451a-8eb7-9099adcbe687.png" height="400" width="width"/>
        </p>
