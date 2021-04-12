## Basic Utils

### getopt 
- sample usage
```C++
#include <unistd.h>
while (opt = getopt(argc, argv, ":if:"i) != -1)){// -1 means no more options to process
	// if no recoginized option is given, ? is returned
	//f: means option f requires an option. if no option is given, getopt returns ?
	// if starting with :, getopt will return : instead of ? when no value is given for f. 
	switch (opt){
		case 'i': 
			do_stuff(); 
		case 'f':
			printf("input args: %s", optarg); 
			break; 
		case '?': 
			break; 
		}
}
```
	- opt is option
	- optarg is the argument, **A global variable**
	- optind is number of arguments. 
	- Misc 
		- **If you see errors, check if you have break in case.**

- std::getenv
	- Basics
	```C++
	#include <cstdlib>
	const char* env_p = std::getenv("PATH"); 
	```

## Operating System
- signal 
	- the right hand side is the handler.
	- signal(SIGINT, somefunc)	//this will hijack ctrl-c
	- signal(SIGPIPE, SIG_IGN)	//ignore broken pipe? (the process reading a pipe or socket. SIG_IGN means to ignore it.)
	- signal(SIGTERM, finish)	//SIGTERM is an administrative signal sent by another process to terminate. Kernel will never send this.

## Third party libs
- yaml string: what is yaml about? map? (a state machine that acts like std::ostream)
- yaml_cpp: **weird: emit << YAML::Key << " topics" << YAML::Value << YAML::BeginSeq;** will print " topics" instead of  topics. 
	- also, "" empty string doesn't work here. 
