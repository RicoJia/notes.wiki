## Overview
- Concepts
	- Soft-real time: missing a few deadlines are okay, like the sound system. 
- Project Overflow
	- Ghost + SLS -> Squid Shelf
- Question
	- Spacetime? (message involving space and time)
	- where are the inputs to gateway?	
	- Octopus? Wirelessque?
	- Is Andre part of the team?

- High Level goals: Smart Shelf, for LunaStore(3 coolers, high end vending machine). Humpstore (startbucks)
	- Monday 
	
- System Level thingking
	- Real time is a big issue. Every node might be a single point of failure (SPOF), and the entire cart will be lost. More servers do not solve this problem. 
	- A Bagtum is a batch of 10s of all sensor data that flows from one node to another. If one node is down, the bagtum will be queued on a hard disk. Else, it will end up in the hard disk
	- Comments: better than losing the entire cart. We still needto increase each node's reliability 

### Networking Project
- First task: sending alerts. Once the server goes down, send alert. 
	- microclient: microcontroller 

- This is replacing multi-cast(?) UDP FastRTPS using TCP socket
	- Statically linked Library
		- For failure msgs, if the receiver is not alive, then it moves on to the next item in the list. 
			- So iterate thru the same list of sockets every time?
			- Each subscriber will receive a msg, decode it, and push it onto a SRMW Queue
			- each msg is 1 byte - 20MB
	- Connector: 
		- each node will have a connector but the connector can only handle one topic at a time. 
	- In the future, more topics can be handled and save on some sockets. 
		- the network layer will clean up opened sockets, once connectors are deleted. 
	- Each Python Node will serialize (nanopb) & Deserialize (protobuf). Each node is reponsible to have both. Does the connector have these two?
	- The discovery server 
		- maintain a list of subscribed/published topics.
		- Each node will send a **heart beat**, the server will ping back the list of received topics. 
- Implementation
	- Workflow:  Does a node talk directly to another node's socket, while talking to the discovery server at the same time? yes 
	My thought is: nodeA contacts Discovery server -> Discovery server tells node A that B and C are subscribers -> A talks to B, C 
	-> B drops connection -> A still tries to talk to B -> Discovery Server finds out B's missing by heartbeat -> Discovery Sever 
	informs A up A's heart beat thread, and A closes socket with B.(done on another thread sending heart beat. )
		- if lease is up, then we think the connection is dead?

		- About ticket QA471: what is "rematching?" if it means "rebuilding connection with Discover Server", how come socket with a different port name is 
		dead when we say "rematching" fails

- Meeting
	- Right now pair. Alerts. (rematching - publisher can't find subscriber) 
	- Receiver -> 
	- Every 10 s the debugging page is freshed
		- Get yaml going
	- 21000 is the discovery server


