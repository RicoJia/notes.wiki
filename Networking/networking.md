## Basics

- Socket
	- Port is a 1 - 2^16 number, used for differentiating application on the same ip address. 
	- IP Address + Port number = socket. 
	- Webservers always use 80 as their port number. But this can be randomly assigned. Since there's only
	65536 number, this is not really a safety feature. 
	- Once a connection is gone, the socket should be cleaned. 

- Serialize & deserialization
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
