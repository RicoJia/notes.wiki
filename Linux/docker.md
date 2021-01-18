# Docker
## Basics
1. Motivation:
    - so many operating systems to update. docker is a process that runs separately on your system, it has its own file system, network. If you don't set a port to connect to it, you won;t get it. 
    - Technology: emulates CPU usage, RAM of an operating system, by taking slices of the existing operating system. Then, you install software in designated places. The area of the docker is called **"sandbox"**. 
    - Docker vs Virtualization: 
      1. Docker is a parent process that spans child processes, with cache loaders, cache manager, etc. the kernel space is the same for Linux containers. So the docker will just contain the required User space files to a specific distro. Also, you can run Linux dockers on windows, but currently not windows dockers on Linux. 
      2. virtualization fakes the entire operating system, which needs the a lot of disk space and processing power.   
    - Versions
2. Concepts
 - Image: bundle up all the dependencies. They're just copies of each other. You want to build images. You can give it a "name" as well. You can build an image using docker build     
 - container: an instance of an image? you can execute that container, but not that image.  
 - Ephemeral: means short-lived things, like an application, server
 - How Dockerfile works: docker engine reads Dockerfile to build the image 
  ```
  FROM ros:noetic-ros-core-focal     #start building on top of a verified image on dockerhub, 12.6.3 is the tag of the image. 
  WORKDIR   /code   #make a new directory for all subsequent commands
  ENV ENV_NAME val  # make an environment variable for all your processes. 
  COPY FILE1.json /code/FILE2.json    #copy in application dependencies (.json) to the image
  RUN npm install   #run this command, which is a package manager that install all dependencies .json has
  COPY EVERYTHING inside the current directory to the code directory 
  CMD ["node", ".json"]    #default command for the docker to run  upon booting up. Run node upon booting up 
  ```
  - there's also a docker_ignore file to ignore what not to go into docker
  - There's also docker-compose file, which can create multiple containers at once (whatever you put on the docker-run).   
  

3. Basic Operations:
 - find help: 
 ```docker run --help```
 - build an image from Dockerfile
 ```docker build --tag you_can_name_the_image_here path_to_Dockerfile``` it looks for Dockerfile
  1. Where do docker containters exist? 
   - in /var/lib/docker
  
 - see images on your system 
 ```docker image```
 - `docker run IMAGE_ID` create a container from an image, and run it. You can create n copies of the container. 
  1. create a container named "omnid_rico" `docker run --name omnid_rico rico`
  2. You can append other options to this too `docker run -p Your_value:docker_env_value`  map Your_value to env variable in docker
  3. `docker run -d Image_name` is how to run docker in detached mode (i.e, background)
  **A good reason for doing so is to open multiple terminal sessions for the same container. Then, do**
  `docker run -itd IMAGE_NAME --name CONTAINER_NAME`
  **and in every new terminal session:**
  `docker exec -ti CONTAINER_NAME bash`  
  4. run an interactive container (where you can execute commands in it) `docker run -it`
  5. Run to set a home directory
  `docker run -itd --name CONTAINER_NAME -v $homedir:/home/$USER IMAGE_NAME ` 
  
 - `docker start CONTAINER_ID` launch a container previously created, stopped by `docker stop CONTAINER_ID`. all settings are the same.   
 - `docker stop NAME` is to stop a docker

4. See Processes    
 - `docker ps`: (ps from processes) to see what's running on your docker.
    ```docker ps -a``` gives you what has exited too. 
 - `docker rm CONTAINTER_ID` is what removes a container.
 
5. push to and pull from dockerhub
 - `docker pull image_name` 
 
6. Delete container, images
 - =docker container rm CONTAINER_NAME=
 - =docker image rm IMAGE_NAME=     #this has to come after removing the container

## More advanced operations
1. Run a command in this running container. ```docker exec -ti my_container sh -c "echo a && echo b"```
2. login to a container as root: 
docker exec -it --user root omnid_dockint /bin/bash

## Docker interactive
The goal is to do ROS development on non-Ubuntu machines with minimal differences, so we can
make running programs in the docker container be as close to the host user experience as possible: this means operating with the same user and group ids as the host user, seeing all devices on the host machine, and being accessible via the host’s network settings.

## Docker file
1. If your previous docker image is not successfully built, there's a cache if it's the same name
2. Docker files are not meant to do rosdep, etc. they are only meant for setting up the environment. 

