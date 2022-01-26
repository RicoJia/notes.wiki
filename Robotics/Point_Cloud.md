========================================================================
## Basic Concepts 
========================================================================

1. ```[x,y,z]```, from Lidar, SfM, CAD, RGBD Camera, Depth from images. Iphone has RGBD for face recognition (so cannot be fooled by image)
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/149650025-4e8fbaef-0610-4b44-8c32-3db282adbe9c.png" height="200" width="width"/>
    </p>

    - Perception: object detection, classification
    - 语义分割: how to segment a group of point clouds from another, and interpret them. 
    - Also need to calibrate Lidar and RGB camera. 
    - How to represent a 3D? 
        - use triangles and put them in meshes. But triangles are complex (in older games before)
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/149650021-64e9eba5-cf3b-45e8-bd2e-fa181522a145.png" height="100" width="width"/>
            </p>
        - Voxel grid: wasting a lot of empty cells
        - Octree: can represent an object when there is one, but quite complex. 
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/149650020-2a2f8371-231f-4760-b54e-f628ca154219.png" height="100" width="width"/>
            </p>

2. Challenges: 
    1. Sparsity: point clouds far away will not be recognized properly
    2. Irregular: Not like pixels in a picture. No guarantee that you'll find points within a radius
    3. Lack of texture. 3 ppl walking side by side might be recognized as a car. 
    4. Unordered: will confuse deep nets, just by swapping two examples. 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/149650181-a8d7b9b5-5670-4464-990b-c5b5ad399f03.png" height="100" width="width"/>
        </p>
    5. Rotation invariance for recognition

3. Methods
    1. classical: explanable: controllable. But hard to model semantics. 

4. SLAM: loop closure, registration? what is registration? 

5. Great books: 
    1. probablistic graphical models, principle and techques
    2. Pattern recognition and machine learning (christopher bishop)
    3. Machine Learning, a probablistic perspective
    4. Computer Vision: models, learning and interference. 
    5. Bayesian Reasoning and machine learning. (David barber)
    2. Deep learning: simple, object recognition is much better. But it's a black-box. Requires GPU, FPGA, and **more difficult to find a job LOL**
        - Data collection, date labelling, data training. 

========================================================================
## Programming 
========================================================================
1. open3d
    - ```numpy -> open3d.PointCloud```
        ```python
        # Pass xyz to Open3D.o3d.geometry.PointCloud and visualize
        pcd = o3d.geometry.PointCloud()
        pcd.points = o3d.utility.Vector3dVector(xyz)
        o3d.io.write_point_cloud("../../TestData/sync.ply", pcd)
        ```

    - ```open3d.PointCloud -> numpy```
        ```python
        import open3d as o3d
        pcd_load = o3d.io.read_point_cloud("../../TestData/sync.ply")
        o3d.visualization.draw_geometries([pcd_load])

        # convert Open3D.o3d.geometry.PointCloud to numpy array
        xyz_load = np.asarray(pcd_load.points)```
        [[-3.00000000e+00 -3.00000000e+00 -3.89817183e-17]
        ```
        - **make sure no inf in the point cloud**

    - orientation: red is +x, green is +y. In default view, z is pointing outwards
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/149682786-5df117ea-c055-4639-a02b-3d4c73dcc7b5.png""" height="400" width="width"/>
        </p>
