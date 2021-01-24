# IT notes
- Asana (shying away)
- Confluence (project management, ticket based)
- Gmail: important emails
- Slack shortcuts
    - up + e for slack quick edit, Download app
- Arch Linux
    - I3wm linux window manager

- Team Organization
    - Team: sensors, cameras, control. 
    - 8:45am We, 9:00am Mon, Fri 
    - [stand ups](https://accelrobotics.atlassian.net/wiki/spaces/ST/pages/326008865/Software+Standup+Guidelines) 

- Our advangage: power consumptions; ppl don't like Amazon  
    - One server

- [How the store store works](https://accelrobotics.atlassian.net/wiki/spaces/ST/blog/2020/03/31/201294161/High+level+ARchitecture+-+RFC)
    - Ocean
    - Stand ups
	- Store (learn everything slowly)
        - tracker: locate someone inside the store (To learn more on the tracker talk to Aleksander B)
	- Visualizater (Aleksander), livestream media player
        - Scanner/Gateway - Jose M (For EE) Ashwin (Software)
        - shelves: put a hand in. 
            - Ghost shelf: put a hand in, take a hand out. (Hakan, Bsc Comsci, UCSD, same yr /Filipe P)
            - Ghost image processing Jack-Q(senior scientist, PhD in Physics, USCD, 15 yrs older), for items like banana
            - Sprint Loaded Shelf (SLS, Aleksandar, CMU MSc.EE), for items like gum
            - Taps for beverages. we need to know the XYZ location, 
            - Application team in Argentina
        - Squid Shelf: we can hang it on a case, ghost (Jack Q) is the, TOF is simpler than ghost (use deep learning, camera, computer. What product to be taken)
            - [Aleksander](https://accelrobotics.atlassian.net/wiki/spaces/ST/pages/828834449/Developer+s+Guide+to+Store+Configuration)
                - Camera calibration is hard for ghost 
                    - Camera: detect hand's existence 
                - TOF: no vision, at the moment, super simple to config 
                    - time of flight sensors, on the bottom of the board. For the next two 
                    - TOF is just detecting how many objects have been taken out. 
                - No standard shelves. So squid shelf tries to have a unified shelf. project luna (gas station). Grab and go, 
                    - objective: 90% accuracy for object.                             
            - Attribution: (Soheyl/Ray) 
                - Python -> C
                    - Decoding frames in C++
                - replacing ghost shelf and SLS with Smart shelf.   
            - Gabby, ask about fleet, server 
            - Networking layer, 
                - [Networking](https://accelrobotics.atlassian.net/wiki/spaces/ST/pages/204833561/Network+Framework+to+support+Publisher+Subscriber+infrastructure)
                - Soheyl. System Engineerings. Issue Bugs, 
                - Store Manager will get an alert
                    - Subscriber: scan event, discovery server (ROS2 has UDP problems in the docker container), 
            ```bash
            sudo systemctl start something
            ```
