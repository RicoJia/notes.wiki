
# Commands and Scripting
  
## Bash Commands
 1. Shell: an interface, Common ones are sh (Bourne Shell, created by Steve Bourne), Bash(Bourne Again Shell) less common ones are Tcsh (TC shell), Zsh (Z Shell, bash compatible, with extra oh-my-zsh commands). They run on the same kernel. **All these shell languages run on different shell interpreters, so they are interpreted languages**  
    - bash commands are small programs that resides in /usr/local/bin, etc.
       1. Bash commands are searched in folders specified in $PATH   
       2. you can write small bash scripts, and execute them. 
           ```
               export PATH=$PATH:/place/with/the/file
           ```
    - bash is the default for Mac. Use echo $SHELL to check whether you're using bash.   
       1. dash - basic, POSIX compliant shell, invoked with /bin/sh. Used for maximum portability. Not a good shell to use interactively.
       2. GUI is running on shell. 
       3. Each Linux distro may have different shell, different functionalities but similar. 
    - Terminal: A program that runs on shell. An interface between humans and the machine. The commands we put in are called **Command-Line-Interface** (CMI). Another one is GUI
    - interactive(execute a command u put in) vs non-interactive(execute a script)
    - Login(SSh) vs Non Log-In (terminal you'd have to open manually)
    - configuration files: non-login needs ~/.bashrc, login needs ~/.bash_profile. Mac users uses zsh: ~/.zshrc
    - For ROS, most supported shells are dash, bash and zsh 
    - Network: wget, nslookup, telnet, ping, ssh, scp
    - Shell: Bash, TCSH, alias, watch, clear, history, chsh, echo, set, xargs, setenv, 
    
 2. Basic command
    - whereis show the binary file of a command
    - which : locates a command 
    - less: see what's in a file without text editor. 
    - whoami: prints user ID
    - groups: see all groups of user on your computer. 
    - id: UID, current groups, other groups. 
    - su USER_NAME: switch to a different user? How to create a different user on Linux? 
    - echo THINGS_YOU_WANT_TO_WRITE >> file
 
 3. System commands: **many of these can be found in man bash**
    - hostname: name of the machine. like username @ hostname 
    - date: date and time
    - date %F%N # date %F%N to get the current date
    - basename: strips off the last portion of a string; dirname: strips off the directory portion of a string. 
        - $(dirname ${0})
        - \# expands to the number of arguments. 
   
 4. Interesting tools
    - !v is the most recent command starting with a v. Called "event designator"
    
 5. Process
    - ctrl + z: put process in sleep, and it's still in memory. **ctrl + c kills foreground processes** 	ctrl+c, to kill a processes, quit. it sends a signal to kernel. 
    - foreground, background:  1. check jobs(or ps, which is to see all processes ), top (you can sort by CPU using top!). 2. fg %PID - foreground a job 3. bg % 
    - kill a process
       1. check a list of processes that contain a specific name:
            ps aux | grep something
       2. do either 
            kill pid
            killall process_name
            
 6. Misc Commands            
    - unzip
        - tar.gz: tar -xf archive.tar.gz
    - Reloading a bash file
        -  . ~/.bashrc
    - **tree command**: generates a tree!
        - sudo apt install tree
        - tree -a directory
        - rsync: copy files to ssh computer's folders root folder and above, you don't have access to other folders.

##  Scripting
### Basics
1. Example 
    - chmod +x file.sh   **add execution to all: owner, other group users, all other users.** without this, you will have permission error. 
    - example
        ```shell script
         #!/bin/bash #1. # #is sharp in music, ! is "bang". **Shebang determines which program to run this file.Important because other ppl may not have the same login shell!**. 2. In other cases 
         #Add high level comments
      
         echo "something" #this is a **"shell builtin"**. to see if a command is a shell built in, do ```type echo```

         COUNTRY="Columbia"
         echo "I want to live in ${COUNTRY}"  
         #1. variable is just a key-value pair, with name and memory allocated to it           #2. **No space around =** 3. when referencing a variable, use ${}, or just $if nothing before/after the variable name.  
         #3  **old style is to use `` as $**
        ```     
2. Naming rules
    1. **only letters, numbers, _** 
    2. **do not start with numbers** 
    3. **ppl like UPPERCASE**, since case matters here. 

3. if  
    ```shell script
       if [[ "${UID}" -eq 0 ]]
   ```
   1. **you need spacing after if, before [[. ]]**. 
   2. **"" is used whenever the variable might contain space or is empty. This way, the entire thing is treated as a single argument** Else, the string might be broken into many. 
   3. -eq for equal, = for comparing strings, == is for bash only. -ne is not equal. **You also need space for -eq, so it is a separate word.**
   4. UID is 0 if you execute the script as root, UID is a **shell built-in variable, not an environment variable**.  
   5. [[ is a **bash-only keyword. old way is [**
   then     **#this will be executed as long as the exit code of if is 0. So be careful with what's inside [[** 
    echo "You're root. start installing software."
   else     #**/newline is a command separate, same as ;**
    echo "You're not root"
   fi        #remember to close   
      - read -p VARNAME1 VARNAME2 #reading variables from stdin. 
      - $? is a special operator, returns the execute status of the most recent command. it may return > 1. 

### Misc     
- \ is the to switch lines
- strings are enclosed in "" (expand variables), or '' (print exactly what's in the '')   
- Read Manpage: 
    - ... means you can have multiple of these
    - [] is optional, no [] means not optional. 
    - always read help or man page, see if **there's any dependency on configuration files. Some of these settings might be different**
    - [+FORMAT] means you should include "+"
    - exit returns the return status of the last command
- random number in [0, 2^16]: ${RANDOM}
    - You can also use *sum as well. These sums represent the Hex sum of a huge chunk of data, so the integrity of download can be checked. Sha1sum, sha256sum, etc. Usage: sha1sum file. **Man page said it can be used to read a file or stdin. So it's compatible with pipe. Most commands are like this too!**
    - You can "chain" pipeline: $(date +%s | sha1sum | sha256sum)
    - say you have defined S="asdfaqwer": 
       - echo "$S" | fold -w1 | shuf | head -C1 : fold is to squeeze an input string into 1 byte, shuf is to "shuffle them", head-C1 is to output the string. 
    - system log: log hardware events. you can add to it by ```logger -t tag_name "msg"```. 
  
### Inputs, outputs
1. stdin and stdout: keyboard and pipeline are stdin. Standard output is the screen. if there's an error, the error comes out as stderror
    - echo gives an output, **so it can be used as an stdin thru pipeline**
    - if you want to pass an argument to an **interactive command in a non-interactive way**, use pipeline, **and echo the outputs as many times as required by the input**
    - *Keyboard, Screens are all files. Each file has a file descriptor that tells the way to interact with the file*
        - FD0 : stdin
        - FD1: stdout
        - FD2: STDERR
    - pipe: from one program to another. one program that reads from stdin can take pipe as input, and if it accepts output for stdout, it can send into a pipe.
    
2. Positional arguments
    - ${0} is the path to the script (first thing in the commandline)
    - ${1} is the first argument. 

3. $PATH: lists for searching for commands. Not the same for every computer.
    - The way to check which file is executed for a command is: ```which COMMAND``` , this is the first file on $PATH
    - You can add a custom command by adding to /usr/local/bin. This will have a higher priviledge than /usr/bin. 
        - Check all matching files for a command: ```which -a``` or ```type -a```, they will check $PATH
        - If you delete the file, then bash might put this in a hashed location, which means you need to manually forget all hashed locations. 
    - "A B C": Pass in multiple words as one input 
        - $@ vs $*: **With double quotation marks**, first gives you a list of inputs (starting from the first argument), the latter gives you the all inputs as one input. **Without "" they are the same**
    - shift: shift all positional arguments down by 1, and takes out the first positional argument.
4. Redirection, works with STDIN, STDOUT, files: 
   - **> works with all commands and overwrites the file**,  like echo SOMETHING > FILE. A pipe redirects output from&to a command, not to a file. 
        - \>> is to append to the new file
   - **read LINE < File or ${VAR}** # new line will stop it, so reads only one line  
   - 2>&1: makes STDERR become STDOUT (see file descriptors). 2> means the STDERR in the output, & describes a file descriptor. 2>&1 forces 2 to become 1
        - COMMAND_YIELDS_ERROR | cat #this will not pipe STDERR msg to cat, so you need to convert this into STDOUT,　 
      COMMAND_YIELDS_ERROR　2>&1 | cat or COMMAND_YIELDS_ERROR |& cat　　**cat does not take in STDERR, so  &> or |& redirects both. **
        - STDOUT, STDERR 分流: COMMAND 2>>FILE1 1>>FILE2
   - redirect to the "blackhole": /dev/null. This will only return a new line char. 
   - **getopts**
        ``` shell script
        while getopts 'vl:s' OPTION 
                #1. getopts are used more often, '' is optional, h: means argument is following. OPTION will store the current option, a built-in OPTARG will store the argument. 
                #2. Also, use a while loop to parse all arguments.  
                #if an Option is not there, OPTION will have a random char.
            do 
            case ${OPTION} in
                v)
                    echo "VERBOSE"
                    ;;
                l)
                    PASSWORD_LEN=${OPTARG}
                    echo "now length is ${PASSWORD_LEN}"
                    ;;
                s)
                    echo "SPECIAL CHAR"
                    ;;
                ?)  #? is for one single character. 
                    echo "Please supply valid options" >&2  #send this to STDERR
                    exit 1
                    ;;

            esac
        done
        ```    
### Math 
 - integer math $(())
 - floating point: python -c "print 4.0/5.0"
    ```
        function float_eval(){
            local FLOAT="$(echo "scale=2; $*" | bc -q 2>/dev/null)"
            echo ${FLOAT}
        }
        res=$(float_eval $NUM1)
        echo "the result is ${res}"
    ```
### Control Flow 
- case
    ```shell script
  case ${1} in
    start)  #this is the pattern "start". We try to find **an exact match** here. so you want *. 
      echo "hehe"
      ;; #is to end case. 
    *)  #all other cases
      echo "HEE"
  esac
    ```

- functions
    ``` shell script
          function log(){   #keyword function is optional 
        if [[ "${GLOBAL_VERBOSE}" ]]
        then
            echo "${GLOBAL_VERBOSE}"
            echo "${@}"
        else
            local DUMMY_VAR="${1}"
        fi  
    }
      readonly GLOBAL_VERBOSE='false' #many ppl do it this way
      log 'heh'
    ```  
    - you can create a function in command line, and check that by type -a FUNC
    - Variables don't have to be local, a lot of ppl do that. Global Variables might cause issues when functions try to modify them.  
    - return: -echo: to actually "return something"; -return only works with int exit codes
   
- if
    - if [[ -f FILENAME ]]   #check if file exits
  
  
### help 
- every shell command has help on it. like ```help COMMAND```. 
    - some commands are not shell built-in, like uptime (they might be random shell scripts, programs, stored in /usr/bin/whatever). 
    - Check if a command is shell command use ```type -a COMMAND``` 
    - You need man COMMAND for that.   