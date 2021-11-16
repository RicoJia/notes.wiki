========================================================================
## Basics
========================================================================

### Networking 
- Ip address is part of TCP/IP protocol. TCP is transmission control protocol, IP is internet protocol. An IP address can be public, assigned by ISP, or private, assigned by router. 
	- ```192.168.x.x``` is the "localhost" of a server on the same network
	- Port is a 1 - 2^16 number, used for differentiating application on the same ip address. 
	- IP Address + Port number = socket. 
	- Webservers always use 80 as their port number. But this can be randomly assigned. Since there's only
	65536 number, this is not really a safety feature. 
	- Once a connection is gone, the socket should be cleaned. 
  - **a switch is faster than a router** 
- Lo
	- In ifconfig, lo means "loopback interface", which is the physical connection bw the device with itself or another device of the same type. 
	- A loop back test is used to test if the device can send/receive signals, for hardware failures. 
	- It's always 127.0.0.1, which is called localhost during web server setup. (the local machine)
	- It's not the address your computer uses to communicate with other machines. 

 

- Serialize & deserialization, [Good Read](https://developers.google.com/protocol-buffers/docs/cpptutorial)
	- nanopb (serialization) vs protobuf (deserialization) is for transmitting a data structure over the wire
	- protobuf (proto buffer)
		- invented by google, better than JSON, XML for smaller data packets
			- is compressed binary rather than raw string
			- Not human readable. But JSON, XML is. 
		- definition of data to be serialized is in .proto file. The configs are called msgs. 
			- How it works: they use this pre-determined schema on two ends of transmission ,
			then, they start just using the numbers for transmission. 
				```
                syntax = "proto3";
                message Person {
                  uint64 id = 1;
                  string email = 2;
                  bool is_active = 3;
                  enum PhoneType {
                    MOBILE = 0;
                    HOME = 1;
                    WORK = 2;
                  }
                   message PhoneNumber {
                    string number = 1;
                    PhoneType type = 2;
                   }
                  repeated PhoneNumber phones = 4;
                }
				```
				- uint64, bool, float are sent as scalars; enum is a different type; PhoneNumber is a different type too
				- repeated means array. But before proto3, there's required and optional
				- 1,2,4 are field tags, so they can be used for replacing the actual words. 
		- protobuf can be compiled to generate code in the user's programming language. 
		- **Might be too easy to crack, like pokemon go using MitM Attack**

### TCP, UDP
- TCP
	- checks connection, being able to tell if order is wrong,etc
- UDP
	- Completely ignores connection, no formal connection setup
	- one device yelling to another

### Socket 
- Windows and Linux are different.
	- Build threads, so we have multi-clients. 
- Definitions: 
	- Server listening on  a port and an iP. 
	- clients will send reqeusts
	- Socket is communication over a network, for multoiple processes
		- each process should create a Socket
		- Only when the socket, socket type, and address domain match can two processes communicate
			- Address Domain: (either or)
				- Unix domain 
					- two processes sharing the same file Systems
					- address of socket is a char string, entry in the file Systems
				- Internet Domain (**Most common**)
					- Two computers (hostmachines)
					- Address of socket is the IP address
			- Socket type
				- TCP (aka stream socket)
					- continuous 
						- like a pipe, bi-directional. 
						- Any number of bytes
						- all the ordering is correct
					- does error-checking (order is correct)
						- the other end will get notified if one closes/resets the connection. If connection is lost, then reset. Heavy
						- 
				- UDP (USER datagram protocol, aka datagram socket)
					- message is sent at one shot (8kb)
					- no error-checking
					- So light weight, but unliable 

========================================================================
## OSI model (Open System Interconnect)
========================================================================
1. APplication, User apps like web-browser, 
2. Presentation Layer: compress & encrypt data, like JPEG, MPEG4S, SSH, etc. 
	- encodings such as big-Endian, Little-Endian, UTF8/UTF-16
3. Session: opens & close "sessopms" with the host. VIrtual connection (aka transport connection) is establised, no network communication. (lower layers will send one-time msgs.) 
	- the whole big "sessions" where smaller sessions "transport" sessions and the failure communication take place. 
		- RPC is for remote computer; SQL is for database; x windows  
4. Transport Layer
	- packages, addresses, sends data from session layer (TCP, UDP is here)
	- Firewall 

5. Network Layer: main purpose: finds the way thru. 
	- routes: finds how to get the packet to the socket. Then frame it, and reassemble packets of data (so it will become a complete packet again)
		- logical addressing (ipv4, ipv6)
		- data enc
6. Data Link Layer
	- It is a network driver, that controls network card (hardware)
		- Manages Request from 2 competitive layers
		- handles physical addressing of connection. 
	-	Mac Sublayer (media access control): provides network interaction
		- device network interaction 
	- LLC Sublayer (logic link control )
		- addressing and multiplexing ()  
7. Physical Layer: network card

- **Worth mentioning that TCP/IP predates OSI, so it uses Internet Protocol Suite. Just a different partitioning of things**

========================================================================
## Server
========================================================================
- Create a Socket
- Bind a Socket
- listen on a Socket
- accept connection
- send and receive data
- disconnect
1. Create a socket
	```
		socket(AF_INET, SOCK_STREAM, IPPROTO_TCP)	// IPv4 or IPv6 addresses, socket type, or TCP/UTP.
		Returns a descriptor referencing the socket.  
		close(server_socket or client_socket)
	```
	- port number: 18000, 80 is default, but you sometimes need super user priviledges. 
	- socket is just allocating resources. SOCK_STREAM is like a file stream, but that goes to client. 
2. Bind a socket
	```
	if (bind(server_socket, (SOCKADDR*)&service, sizeof(service)) == SOCKET_ERROR)
	{printf( bind_failed); 
	closesocket(server_socket);}
	)

	sockaddr_in service;	//structure for storing IPv4
	service.sin_family  AF_INET //address family
	service.sin_addr.s_addr = INADDR_ANY;	//
	service.sin_port=htons(5555)	//this port number should be > 1024. 
	#Remember addr can come from either the same machine or different machines on the network. 
	```
3. Listen Function	
	- listening: telling the operating system to listen. 
	```
		if (listen(server_socket, request_queue_size) == SOCKET_ERROR)) printf("ERROR listening on socket"); 
	```
4. Accept Connection
	```
		SOCKADDR_IN client_addr
		SOCKET client_socket
		int clientAddrSize = sizeof(clientAddr)
		client_socket = accept (server_socket, (SOCKADDR*)&clientAddr, &clientAddrSize) != INVALID_SOCKET	#wrapper with the client socket and the connection itself. 
	```
5. receive 
	```
		recv(client_socket, buffer, sizeof(buffer), 0)
	```
6. disconnect

- 3-6 can be summarized as 
	``` cpp
	while loop: 
		confd = accept(NULL), null is to accept any sort of connection (a single HTTP client request?); 
		// confd is what we actually use to the client. The original socket is still olistening. accept is blocking. 

		memset(recvline, 0, MAXLINE)	#reset the char buffer
		while (n = read(confd, recvline)){
			bin2hex(recvline);	//HTTP request is binary. convert that to HEX
			}
		snprintf(buff, "Hello")	//server write a response to a buffer. 
		write(confd, buff)
		close(connfd)
	```
- **SHould be able to work with a web browser**
	- build using cmake, run it.  
	- open browser, localhost:port_num; if no port_num specified, then it's by default 80. 

========================================================================
## Socket 
========================================================================
- what is a socket?
	- an "endpoint" (**end point is not a networking term**) of a bi-directional inter-process communication flow. 
- an endpoint = IP address + port number. A socket is bound to an endpoint. 
	- IP address is 4 bytes. 
	- Every TCP has 2 endpoints (does that mean I need to create 2 sockets??)
		-A: true, your lib creates 1 endpoint for a TCP socket . But the endpoint at the client's side is implemented by them. Additionally, you're using ServerSocket, which implements a socket servers can use to listen on a port and accept connections.

	- Once we accept a connection, a new socket is created bound to the same local point, and has a remote endpoint set to the client address and port. 
	- Can we connect this to the web? 
		- A: unless you use URL sockets, which is a related class. 
	- Make sure your socket doesn't clash with other nodes. 

========================================================================
## Multi-Client Server model
========================================================================
- Select Function
	
- Non-blocking socket


========================================================================
## Custom Lib - [crow](https://github.com/CrowCpp/crow/blob/master/docs/getting_started/your_first_application.md)
========================================================================
- What does crow do? - create websocket, webservers, etc. 
- Add route (end points) to your app ??
	```
	CROW_ROUTE(app, "/")([](){
    return "Hello world";});
	```
- run your app, once happy with route settings
	```
	app.port(18080).multithreaded().run();
	```

========================================================================
## Commandline tools
========================================================================
- netstat -plntc
- ```sudo arp-scan``` to scan devices on the same network
