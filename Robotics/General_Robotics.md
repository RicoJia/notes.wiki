========================================================================
## Forward Kinodynamics
========================================================================
1. Roll-Pitch-Yaw are euler angles (Tait-Bryan). 2 orders: 
    - XYZ (x pointing forward, mobile vehicle)
    - ZYX (z pointing forward, gripper)

2. Angular Velocity `R_dot = w x R`
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/143315025-4a60f5ba-b03b-40be-a919-58d3774ef734.JPEG" height="400" width="width"/>
    </p>
    
    - The write them in a group: 
        <p align="center">
        <img src="https://user-images.githubusercontent.com/39393023/143718806-847d20da-0b85-467c-9887-dd6137c81216.png" height="100" width="width"/>
        </p>

3. Another way to prove `R_dot = w x R` due to rotation is from rodrigue's formula, `R = e^(w theta)`. Notice the use of skew-matrix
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
## Behvaviors 
========================================================================
1. Behavior Tree 
    - [Ref](https://roboticseabass.com/2021/05/08/introduction-to-behavior-trees/)
        - example: https://github.com/sea-bass/turtlebot3_behavior_demos
    - [Pytree reference](https://roboticseabass.com/2021/05/08/introduction-to-behavior-trees/)

2. Intro 
    - executable nodes are: conditional node (1 tick), and executable node
        - leaf nodes = executable nodes
        - Tree starts from left to right. If root returns failure, then it's a failure
    - 4 types of control nodes: 
        1. sequence (all nodes must return true)
        2. fallback (one node returns true)
        3. Parallel (nodes will execute in parallel, not necessarily true parallelism)
        4. Decorator (modifies result of child), can invert, force a result, or repeat
            - Only one child!
    - Infrastructure
        1. Blackboard: 
            <p align="center">
            <img src="https://i0.wp.com/roboticseabass.com/wp-content/uploads/2021/05/bt_mobile_robot_blackboard-2-2.png?w=930&ssl=1" height="400" width="width"/>
            </p>
3. Pros and Cons: 
    - reactivity: check if battery is okay at every single step. Easier to do it wtih state machines, than with BT
    - So finite state machine with bt in it.

4. The combo: py_trees, py_trees_ros, rqt_py_trees
    - py_trees_ros publishes all nodes in tick()
        
### Py trees
1. pytree ros
    1. Installation: ```py_trees``` need ot be ```pip install .```

2. Code review (read the behavior tree example first)
    1. 5 elements: Selectors, Sequences, Parallels (these are composites), Decorator, and Behavior
    2. Behavior
        - behavior.attach_blackboard_client: create blackboard client, store it, and return it
        - Setup_with_descendents: call setup() on descendents too
            - Alternatively: py_trees.trees.BehaviourTree.setup()
        - tick():
            1. call initialise() if not running 
            2. call update()
            3. update status
            4. yield itself. So you must use for ...
        - tick_once():
            1. for _ in self.tick()
        - iterate():
            yield the leaf child nodes first, then finally itself.
        - stop():
            calls terminate(). terminate(new_status)
            - terminate() is called when a behavior ends
        - had_parent_with_name(): searches through all parents
        - Behaviors:
            ```
            ConditionalBlackboardSet: generic condicitonal that writes values to blackboard on success/failure of the outcome.
                - In init: 
                    - get blackboard keys, success_write (function(blackboard)), default None, and failure_write
                    - get ```condition(blackboard)```

                - In update:
                    - Check condition(blackboard). If success, then try checking success_write if defined. Else, try failure_write 
            ```
    3. composites: Selector(Fallback), Sequences, Parallels
        - Selector: keeps going until one succeeds
        - Sequence: keeps going until one fails
            - memory: if previous tick is RUNNING, resume from there.
        - Parallel:
            - in one tick, all behaviors are ticked (though sequentially, on a single thread)
            - Note that if one child fails, SuccessOnOne doesn't work (it only works with child that that's invalid/success)
    4. render dot tree:/home/rjia/third_party_installs/py_trees/py_trees/demos/context_switching.py
    5. decorators: 
        ```
        decorator class: 
            - Init
                1. check if child are Behaviour
                2. has children (only one child?). decorated is its first child
            - tick:
                1. initialise  itself
                2. call decorated.tick() (all its children too)
                3. self.update()
        Condition(Decorator):
            - self.update():
                1. check if decorated is in a desire state (default is SUCCESS). 
                    - If so, return SUCCESS
                    - Else: return FAILURE
        SUCCESS_IS_X:
            - self.update(): returns X when state becomes SUCCESS
        FAILURE_IS_X:
            - self.update(): returns X when state becomes FAILURE
        Inverter:
            - self.update(): returns not(state)
        Oneshot: 
            1. self.tick(): ticks through all children. When final_state is set, call self.update(), and calls self.stop() 
            2. self.update(): keep running and return decorated status until final_state is set. 
            - self.terminate(): called when decorated status is not RUNNING. 
                - Then check if final_state is set, and check if it's policy value. Set final_state
        Timeout:
            - self.update(): when time is up, return failure
        StatusToBlackboard: 
            - init: creates a blackboard, gets a variable, rip the variable's first part before '.', 
            - update: set blackboard variable to value: child.status (success/failure)
        EternalGuard?
        ```

    6. Blackboard: fake "Singleton" by using class variables and static methods
        ```
        1. client = Behaviour.attach_blackboard_client: create Client object: -> Blackboard.clients[Client.unique_identifier ] = Client.name
        2. client.register_key("number_of_noodles", Access.write): Blackboard.metadata[remapped_key].write.write.add() # write is actually a Set object. this param is added to this set
        3. self.state.number_of_noodles = 32 # now you can write to this param, Note, you are calling this __getattr__ func, so the attr will be fetched from here
        ```

    6. tree:
        ```
        1. behaviour_tree = py_trees.trees.BehaviourTree( root=root): just setting vars

        2. behaviour_tree.setup(timeout=15)

        3. behaviour_tree.tick_tock(
                period_ms=500,
                number_of_iterations=py_trees.trees.CONTINUOUS_TICK_TOCK,
                pre_tick_handler=None,
                post_tick_handler=print_tree
            )
        tick_tock is to call self.tick(pre_tick_handler, post_tick_handler), until interruption -> tick: 
            1. call all pre-handlers (can be a list)
                - calls all visitor.initialise() 
            2. Call all ticks: (let all visitors to visit?)
                - call all ticked node.visit(visitor)
            3. call iterate on all tree nodes
                - calls all iterated nodes.visit()
            4. Calls all visitor.finalise()
            5. call post_tick_handler
        ```

    7. Additionals
        1. Conditional
            ```
            conditional_behavior = Conditional(
                condition=check_blackboard_predicate,
                blackboard_keys={'board_waypoint'}
        )

            class Conditional(py_trees.behaviour.Behaviour):
                def __init__(self, name: str, condition, blackboard_keys: Union[List[str], Set[str]]):
                    super(Conditional, self).__init__(name)
                    self.blackboard = py_trees.blackboard.Client(name=name)
                    for key in blackboard_keys:
                        print(f"registering {key} for read access")
                        self.blackboard.register_key(key, py_trees.common.Access.READ)
                    self.condition = condition

                def update(self):
                    return self.condition(self.blackboard)
            ```
        2. Visitors:
            ```python
            1. class SnapshotVisitor()
                - initialize visited, previously visited ()
                - And a bunch of other variables

            2. def post_tick_handler(snapshot_visitor, behaviour_tree):
                print(
                    tree_str = py_trees.display.unicode_tree(
                        behaviour_tree.root,
                        visited=snapshot_visitor.visited,
                        previously_visited=snapshot_visitor.visited
                    )
                )
                - This displays a tree.
            3. behaviour_tree.add_post_tick_handler( functools.partial(post_tick_handler, snapshot_visitor))
                - This binds snapshot_visitor to post_tick_handler
                - adds the print as post_tick_handler
            4. behaviour_tree.visitors.append(snapshot_visitor)
            5. behaviour_tree.tick_tock()
            ```


========================================================================
## Motor
========================================================================
### General
1. all motors work by magnets being attracted to & propelled from each other. 

### Servo 
1. [Nice vid](https://www.bilibili.com/video/BV1Sa4y1J7VB/?spm_id_from=333.788.recommend_more_video.0)
    - velocity is defined: 60 deg/time. Usually 0.11-0.21/60deg
    - Voltage: 4.8v, 6v. Higher the voltage, the better torque
    - Current, usually not provided, but usually no load: <400mA, with load > 1A. Of course, motor near the ee has lower current. 6v, 5A power source is good.
        - If on battery, need LDO (Linear regulator); 同时可能要稳压
    - gear box is to reduce speed, and increase torque.
        - 行星减速箱, planetary gears: transform very large torque in compact form.
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/167327749-88d1e669-4d61-4334-a010-a78175d02709.png""" height="400" width="width"/>
            </p>
        - at the ee, use 谐波减速器, harmonic gear drive
        - harmonic drive: misaligned stator and output rings' teeth will become a wedge. Inserting the flex's tooth into them will cause the the two rings aligned. 
            <p align="center">
            <img src="https://user-images.githubusercontent.com/39393023/167340712-bbabb1d8-2f85-477e-91bd-c8649251890b.jpg""" height="400" width="width"/>
            </p>

2. Disadvantages: 
    1. Closed loop control is pretty coarse: encoder needs to be more precise; 
        - deadzone (or deadband) is certain input, but zero output
    2. closure can be aluminum, better cooling
    3. metal gear is harder

3. Nice article for troubleshooting [see article](https://its201.com/article/fang_chuan/51557069)
    - 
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
    - Can be noisy. 
    - Cannot accelerate very rapidly 

6. Zero-gravity?
    1. In low gravity, Korioli force and M are small. Only consider Gravity & friction terms
        ![v2-845a6a3743095cd8b574f45e297d44f9_1440w](https://user-images.githubusercontent.com/106101331/188288389-d7041017-7ab3-4855-8931-260c194f8157.jpg)
    2. H(G) is a matrix of trigonometric functions of joint angles.
        ![v2-93d5ab6e9c4a3c337f7b0fc3e395ee16_1440w](https://user-images.githubusercontent.com/106101331/188288654-662aa251-7c31-44ed-8e90-4b38b60d218f.jpg)
    3. There's a solution to H. But we need to estimate ```Pi_G```. So we let the joint travel at very low speed, forward and backward, measure the torques. Then we can get an estimate of ```Pi_G``` as the psudo-inverse as shown below
        ![v2-c00760df5cc59d02d573b7539feca8ea_1440w](https://user-images.githubusercontent.com/106101331/188288653-a6de5682-d43c-46b7-b721-efdf22cc3d90.jpg)
        ![v2-3fe25632e7e1f6706a4ff4223e016f23_1440w](https://user-images.githubusercontent.com/106101331/188288656-a1f6d16c-b3ba-4983-98c1-34550d601ce6.jpg)

========================================================================
## Sensors  
========================================================================
 
1. torque sensor: there are two types: using "serial elastic actuator" (联动轴) and emasure angular differences, or measure strain with resistive strain gauge
    <p align="center">
    <img src="https://user-images.githubusercontent.com/39393023/166487015-78e6c9d1-7c73-44eb-8820-91e65d115d85.jpg""" height="500" width="width"/>
    </p>
2. LIDAR technology
    - Tech
        - HDDM: high definition distance measurement; 1.5km retro-reflective tape
        - Laser (Light Amplification by Stimulated Emission of Radiation) can operate in IR range.
        - Sick: tim571, 0.05m - 25m, Hokuyo: 10m
    - diffuse reflectors, like matte surface, or reflective tape, scatter light in many directions
    - specular reflectors, like a mirror, reflect infrared in different angles. So you may not get a signal at all.
    - glasses, light rays can be refracted and bend light travel paths
3. Ethernet cable is better than USB:
    - more physically robust
    - More robust in electrically noisy env
    - faster speed: Ethercat can do real time. USB3.1 10Gbps, 3.2 20Gbps; ethernet: 10, 25, 40, 100 Gbps
    - Power over Ethernet

========================================================================
## 3D Printing 
========================================================================
1. You need a "slicer" to convert stl to steps. https://www.learnrobotics.org/blog/convert-stl-g-code-3d-printing/

2. Things to check for 3D printing: 
    1. Y-axis bolts. (bottom)
    2. Bed should be loose. 
    3. Bed motion should be smooth  
        - Check rollers below the bed. Rollers should be loose
    4. Lower the nozzle to the lowest. There should be a gap between the nozzle and the bed. 

3. Work flow:
    1. Connect to power. 
        - Preheat PLA
    2. ```prepare -> autohome```
    3. move-> Z to zero
    4. Disable stepper motor
    5. ```move -> manually change z offset to fit a piece of paper underneath```
        - Springs should turn to the right to lower the bed
    6. Auto leveling
        - It goes to 4x4 positions to find the level spot

4. Nozzle cleaning: 
    1. The 90 deg method
        1. heat up your nozzle to 200. 
        2. go to ```control```, change nozzle temp to 90
        3. when it hits 90, pull the filament out.

5. Misc:
    1. Tnut

========================================================================
## Misc 
========================================================================
1. docking & undocking: **kobuki** has some interesting stuff there.
http://wiki.ros.org/kobuki/Tutorials/Automatic%20Docking

2. Simulators:
    - Gazebo: Physics Engine, ODE, bullet, simbody, DART -> OGRE(object-oriented graphics rendering engine)
    - Webots come as a close second

3. robot code: 
    - Know what can fail: Manip, perception ..., and add error handling
    - Important rule: **LOG EVERYTHING**: the world is more hairy than you think. Reproducing the issue 
    - Have different types of errors, not just a simple return True
    - Decorator: on high level of the stack, we need to wait for hardware to respond, etc., time spent gets lost in noise
    - If it's training, save the intermediate results in a rolling buffer (if something breaks)

4. Snapshot-logger Kafka: Say we have `/point_cloud` on the robot.
    1. serialize the message using protobuf.
    2. ros bridge: -> kafka topics
    3. On the server, need java to run kafka, and the zoo keeper (sync)
    4. create kafka topic using a kafka script
        - What does a kafka log look like? Stored as ordered, immutable partitions, which then are ordered, immutable segments in files: each segment has `.index` and `.log` Each `.log` has records `timestamp, key-value, metadata`
        - store events as logs temporarily with a retention policy. Otherwise, you have to have a huge monolith database.
        - timescale db to permanently store; else, Amazon S3.
        - Can read with an `index`
    5. Kafka consumer subscribes to the topic.
- What you get from kafka:
    - retention
    - Fault tolerance
    - Partition: a topic can be broken down to different partitions
        - from a list of brokers, the zoo keeper elects the leader broker, the broker that handles the current partition
        - So consumers' reading can be parallelized
