# Linux note
Founding Philosophy: 
1. small programs, each prgram is very good at tis job.
2. (input -> process -> output)

Good ways to learn
1. customization is a good way to learn
2. sometimes documentation is bad. you need to read the source code. 

## Basics -------------------
 1. Operating System: designed in 1956
   - MS is poppular because **it's pre-installed before coming out of factory**. Also, the eco-system is big: 1. most repair shops deal with Windows 2. So many software developed on Windows 3
   - **Linux is small and software is installed in pre-designated places, so during reboot, /temp will be cleaned. Windows is huge and software is installed anywhere.**   
   - Linux has strict access control, root is not freqeuntly used. That's why it's hard to make Linux Virus.
 2. HIstory: invented in 1991, there are 60%+ server, Android phones, IBM cloud, tablet, Apache webserver. 
 - **Unix** Clone. Unix: multi-user multitasking operating system developed by Bell Lab.  Written in C. 
   - Multi-user: multiple users can run programs at the same time. 
   - System portability: moving from one brand of computer to another, with minimum change of code. Also, when upgrading the system, the user do not need to input data again. 
   - Program -> Kernel (System calls) -> Hardware
   - Proprietary: Expensive, hard to fix. 

 3. Kernel: flour dough of a cake. **Kernel** can be customized for different flavours. Ubuntu is the biggest (since it's like MacOS), then Debian. Cloud server (Redhat). **Linux commands are all the same!! the kernel is the same as well**. Like DOS in windows. 
  
 - What is Linux: small programs that do one thing well. 
  - A program being executed is a processes
  - Can be created and destroyed
  - Created with an environment: 
   - User ID and Group ID. What is a group ID? 
   - Working Directory
   - Open Files
   - Variables, 
   - Resource limits: max file size, max amount of memory
   - Signal Action Setting? 
  - Can create other processes
  - Can communicate with other processes. 
  
 4. linux has terminal, tty, console. tty is teletypewriter that emulates a teletype writer 
 - Each virtual console (tty)can be switched using: ctrl + alt + f1, f2, f3, f4. and you can switch by alt + left or right. 
 
 
 
### Linux Distro
- Linux Structure 
 1. Application User Interface (AUI)
  - Word processors, compilers
  - Shell: Bash, TCsh, Zsh
 2. API: Language libraries, System Call Interface (But this is still Application Space)
 3. Kernel Space: Memory Management (RAM, Disk), Process Management, File Management (these are core utilities from the GNU project). 
  - Device Driver  
  - BIOS (Basic Input/Output System): **First software to run, it does booting: detecting hardware, confugure it and test it. Then, other parts the OS will start.**. 
 However, a new firmware interface is UEFI (Unified Extensible Firmware Interface), which might replace BIOS with
   1. has a GUI, WIFI network connection
   2. Can boot on a disk larger than 2 TB
   3. Backward, forward compatible. 
 4. Hardware

- **A distribution is how linux installs and updates its softwares. But as a result, each distro has different sets of softwares**: 
 1. Before 1993, users usually needed to compile an application source code into binary levels, then install them into Linux. We want to just pull them down. 
 2. Then we had **Slackware**, which still requires compilation, but versioning and location searching was made easier. (Source based distributions)
 3. Then, we have **Debian** as an alternative, which installs pre-compiled software from the internet. (Debian Distributions)
  - dpkg (.deb) focuses on **Stable packges**, even if older 
  - Ubuntu makes money from Ubuntu Server Support. 
  - Kubuntu, Lubuntu uses the same Ubuntu software stack. But they have different interfaces. 
 4. 除了Debian, 还有Red Hat 系？？ (RPM, Red Hat Package Manager). 
  - RedHat -> Fedora, CentOS. Redhat diverted from Desktop to Servers, Fedora becomes testbed for Red Hat Software. After Quality Assurance, software will go to Fedora Linux. RedHat sells "subscription" so ppl can get access to the Red Hat community. 
  - CentOS: RedHat only owns the logo of the software **on Red Hat public servers**. CentOS installs all software on Red Hat Public Servers. Binary Compatible. This is community support, so organizations might wanna pay RedHat instead. 
  - Suse
  
- Other Distros
 1. redhat: you can run multiple virtual servers on top of the red hat server (virtualization, means runs one computer as a software on another computer). It has "openstack"
 2. Ubuntu: developed in 2003, has Ubuntu desktop and ubuntu server. 
 3. Fedora: NASA: fedora servers. GUI is fast. Also has desktop and server
 4. Kali Linux: for Hacker. Hacking tools. Accessing to system. 
 5. Suse: 1994. IBM Watson OS. IBM is a huge fan of it. 


### File System
1. Basic structure of **UBUNTU**: This is called the tree program. 
 - home file systems, private for each user
 - root file system
 - /usr file system, sharable read-only programs and data
  - /usr/bin: files to execute
  - /usr/lib: shared libraries for programs
 - /var: "variable data files", logs. 
 - /dev: hardware devices
 - /etc: Important files for system config, like IP address
 - /opt: add on software 
 - /sbin: system binary files, used only by root
 - /bin: binary files for commands
 - /lib: shared libraries, kernel modules
 - /mnt: mount points
 - /media: removable media devices
 - /run: run time temporary data, used to be stored in var
 - /proc: enables processes and kernels to interact
 - /snap: Ubuntu snap: packages programs and all their dependencies together
 
2. File types
 - Ordinary Disk files
 - Directory files (files that contain other files)
 - Special Files, for extra devices.  

3. File names
 - Special characters, such as *, &, /, should be avoided. 
 - * is wild card, ? is one whatever char.    


4. Permission
 - ls -l is to see file permissions
 - drwxr-xrwx   d means directory, else it will be _. r is read, w is write,x is to execute. user|group|other (other ppl on the computer can read the file. ). **For a group, r means to see what's in the folder, w means to move files around. x means entering that directory** 
 - 2 ways to change file permission: 
  - chomd u+x, or # - is to remove, u g o are user, group, others.  
    Or **chmod u=x, o=wx**
  - chmod 755 (each number is binary representation of rwx combination.), is common to set python script. chmod 664 is to set python script back to its original permissions. 

5. Play around users and groups
  - Add/delete users
    sudo useradd USERNAME
     - if you see $ when you login, that's dash shell. Check the default shell interface.  
  - change password: 
    ```
        su
        password USER
    ```
  - Switch between users: 
      ```
        getent passwd #to see all users
        getent groups   #see all groups
        su #switch user
        su USER
      ```
  - Add a group 
    ```
        sudo addgroup lol
    ```
  - make a user in sudo group: 
    ```
        su 
        usermod -aG sudo USER
    #**restart the User**
    #verify it's in sudo group: 
        groups USER
        sudo ls /root  
    ```
 - change owner if you get readonly issues: 
     ```
         sudo su    # 1. chown needs sudo priviledge, so User needs to be in sudo admin group.   
         chown (-R for folder) $USER:$USER folder_or_file 
         chgrp (-R for folder) $USER:$USER folder_or_file 
     ```   

6. package management
 - everything inside ubuntu repo is very well tested. eveyrthing else is not. 
Debian uses APT, and APT has too many commands. 

 - apt-get: apt is one level above apt-get.Repositories are servers for software downloads. 
   -  /etc/apt/sources.list.d lists servers to search from.   
   - /etc is configuration file
   - apt-get remove keeps the configuration files. If you don't want them, do apt-get purge.
 - apt-cache
  - apt-cache search something: lists all softwares installed.
    you can also use aptitude to see status of those related files as well.
    ```
        aptitude search vlc
        #c means config files, p means not existing on system, i means installed.  
    ```     
 - install Deb
 sudo apt install path_to_deb_file      

### Misc
- Binary Compatible: you can swap it out with another binary without noticing any changes. 
 - I use rip for safe deletion. 
- regular expression
 - grep, vim can use regex. **when you search in vim, DO NOT enter space, if there's no spacing.**. When using grep, do grep -E, so we're making sure to use extended regex.  
 - commands
  - ^a means line begin with a.  
  - a\{3} means 3 consecutive a.
- username must be less than 8 char, because a lot of commands like ps displays"<"8 char and '+'. This is historical
- head -c32: the first 32 bytes of data,basically the first 32 char of a Hex

- help
    man ls:    
        /someword is to search, 
        j,k is down and up. 
        man cd doesn't exist because cd is not a program. but you can try help. 
        man was invented before www. so there's no manual pages that have no hyperlink
        man 2 mkdir vs man mkdir are the same. 
    info: emac style keys. 
        info for the "new tools"? it's better than man
  
## Bash Commands -------------------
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
   3. Each Linux distro may have different shell, different functionality but similar. 
  - Terminal: A program that runs on shell. An interface between humans and the machine. The commands we put in are called **Command-Line-Interface** (CMI). Another one is GUI
  - interactive(execute a command u put in) vs non-interactive(execute a script)
  - Login(SSh) vs Non Log-In (terminal you'd have to open manually)
  - configuration files: non-login needs ~/.bashrc, login needs ~/.bash_profile. Mac users uses zsh: ~/.zshrc
  - For ROS, most supported shells are dash, bash and zsh
 
 - Network
    wget, nslookup, telnet, ping, ssh, scp
 - Shell: Bash, TCSH, alias, watch, clear, history, chsh, echo, set, xargs, setenv, 
    
 
 2. Basic command
  - whereis show the binary file of a command
  - which : locates a command 
  - less: see what's in a file without text editor. 
  - whoami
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
   - # expands to the number of arguments. 
   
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
               
# ---------------------------------------------------------------------------- Script ----------------------------------------------------------------------------
## Basics
0. Example 

 - chmod +x file.sh   #**add execution to all: owner, other group users, all other users.** without this, you will have permission error. 

 - #!/bin/bash    1. # #is sharp in music, ! is "bang". **Shebang determines which program to run this file.Important because other ppl may not have the same login shell!**. 2. In other cases 

 - Add high level comments

 - echo "something" #this is a **"shell builtin"**. to see if a command is a shell built in, do ```type echo```

 - COUNTRY="Columbia"
   echo "I want to live in ${COUNTRY}"  
   #1. variable is just a key-value pair, with name and memory allocated to it
   #2. **No space around =** 3. when referencing a variable, use ${}, or just $if nothing before/after the variable name. 
    - **old style is to use `` as $**
   #Naming rules: 
    1.**only letters, numbers, _** 
    2. **do not start with numbers** 
    3. **ppl like UPPERCASE**, since case matters here. 

 - if [[ "${UID}" -eq 0 ]]　
  #1. **you need spacing after if, before [[. ]]**. 
  #2. **"" is used whenever the variable might contain space or is empty. This way, the entire thing is treated as a single argument** Else, the string might be broken into many. 
  #3. -eq for equal, = for comparing strings, == is for bash only. -ne is not equal. **You also need space for -eq, so it is a separate word.**
  #4. UID is 0 if you execute the script as root, UID is a **shell built-in variable, not an environment variable**.  
  #5. [[ is a **bash-only keyword. old way is [**
   then     **#this will be executed as long as the exit code of if is 0. So be careful with what's inside [[** 
    echo "You're root. start installing software."
   else     #**/newline is a command separate, same as ;**
    echo "You're not root"
   fi        #remember to close   
   
 - **how to test a command: type it out on Command Line** 
 - read -p VARNAME1 VARNAME2 #assigning variables. 
 - $? is a special operator, returns the execute status of the most recent command. it may return > 1. 

1. Misc     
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
  
2. Inputs, outputs
 - stdin and stdout: keyboard and pipeline are stdin. Standard output is the screen. if there's an error, the error comes out as stderror
   - echo gives an output, **so it can be used as an stdin thru pipeline**
   - if you want to pass an argument to an **interactive command in a non-interactive way**, use pipeline, **and echo the outputs as many times as required by the input**
   - *Keyboard, Screens are all files. Each file has a file descriptor that tells the way to interact with the file*
    - FD0 : stdin
    - FD1: stdout
    - FD2: STDERR
    
 - Positional arguments
  - ${0} is the path to the script (first thing in the commandline)
  - ${1} is the first argument. 
 - $PATH: lists for searching for commands. Not the same for every computer.
  - The way to check which file is executed for a command is: ```which COMMAND``` , this is the first file on $PATH
  - You can add a custom command by adding to /usr/local/bin. This will have a higher priviledge than /usr/bin. 
   - Check all matching files for a command: ```which -a``` or ```type -a```, they will check $PATH
   - If you delete the file, then bash might put this in a hashed location, which means you need to manually forget all hashed locations. 
   - "A B C": Pass in multiple words as one input 
   - $@ vs $*: **With double quotation marks**, first gives you a list of inputs (starting from the first argument), the latter gives you the all inputs as one input. **Without "" they are the same**
   - shift: shift all positional arguments down by 1, and takes out the first positional argument.
  - Redirection, works with STDIN, STDOUT, files: 
   - **> works with all commands, overwrites the file**,  like echo SOMETHING > FILE. A pipe redirects output from&to a command, not to a file. 
    - >> is to append to the new file
   - **read LINE < File or ${VAR}** # new line will stop it, so reads only one line  
   - 2>&1: makes STDERR become STDOUT (see file descriptors). 2> means the STDERR in the output, & describes a file descriptor. 2>&1 forces 2 to become 1
     - COMMAND_YIELDS_ERROR | cat #this will not pipe STDERR msg to cat, so you need to convert this into STDOUT,　 
      COMMAND_YIELDS_ERROR　2>&1 | cat or COMMAND_YIELDS_ERROR |& cat　　**cat does not take in STDERR, so  &> or |& redirects both. **
     - STDOUT, STDERR 分流: COMMAND 2>>FILE1 1>>FILE2
   - redirect to the "blackhole": /dev/null. This will only return a new line char. 
   -. **getopts**
        ```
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
3. Math 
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
4. Control Flow 
 - case
  case ${1} in
    start)  #this is the pattern "start". We try to find **an exact match** here. so you want *. 
      echo "hehe"
      ;; #is to end case. 
    *)  #all other cases
      echo "HEE"
  esac
 - functions:
    ```
      function log(){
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
  
  
5. yes response to a question: -y. 
6. every shell command has help on it. like ```help COMMAND```. 
 - some commands are not shell built-in, like uptime (they might be random shell scripts, programs, stored in /usr/bin/whatever). 
 - Check if a command is shell command use ```type -a COMMAND``` 
 - You need man COMMAND for that.      

## Old Stuff

4. user tools + package manager + kernel. this is  
5.  ctrl+Fd?e
terminal (teletypewriter) takew keyboarw inpuq -> shell -> terminal output.
    tty (is terminal emulator). terminal emulates physical devices. ctrl + alt +f1 to login page
    counsel?, ctrl+ alt+f2 is your current interface. ctrl+alt+f3 is tty3, ctralt+f4 is tty4. (two different virtual counsels)
    on a tty, you alt <-,  
    


        
10. ln -s creates a file that links to another file?



12. Search in bash:
    a. ctrl + r.  searches command line through history in reverse order. 
    b. You type part of the command, and up and down like Matlab to auto complete. but you need to 
    
    Use tab completion to list the files in /usr/share/libreoffice/share/config

    Use C-r to find the mkdir command you used to create /home/user/hack/linux

    Use C-r to find the mkdir command you used to create /home/user/hack/linux

    I find C-r cumbersome and prefer to use the arrow keys to search through history based on what I've started typing. (So it will find everything beginning with what has been typed). If you want to enable this, edit ~/.inputrc and add the following lines:

    "\e[A":history-search-backward
    "\e[B":history-search-forward

    Restart bash to apply the changes, or **bind -f ~/.inputrc**. Equivalently, it's like loading these rules using **bind "\e[B":history-search-forward**
    
Assignment. backing up your work .inputrc tells shell how to interpret inputs, such as key strokes.  



14. environment variables 
env, printenv. they can be accessed by processes. 
a. printenv PATH.
b. go export nombre="Rico", so this sets an environment variable (export marks this line for this process and the sub processes, then you can see the variable in printenv VAR).
then printenv VAR

or you go echo $home ($HOME is global environment variable)

PATH:
a. . is not on your path.   you need to do ./something to run "something" in the current directory. Otherwise bash will find "something" in PATH.  
b. export PATH = "$PATH:/new-place"?
 




17. root user can change, read files that they don't have the permission. 
sudo makes you a temporary root user.
if you cannot run an executable using root, you can change its x status and then run it. when you have an external device, you need sudo because root account claims root. 

18. file system
/dev/sda is a file, which is a hard driver. 
mount??

19.  change system name (right next to $.) sudo hostnamectl set-hostname <name>         
20. stdin: reading input 
stdout: printf
grep: lets you search for strings. once it starts running, it will start searching. 
    - grep -Ril "text-to-find-here" . means to find files that contain certain text
    
    
pipe: from one program to another. one program that reads from stdin can take pipe as input, and if it accepts output for stdout, it can send into a pipe.
eg.,  ls |grep Document, to search Document in the string from ls.
	echo "hello world" >>file    so it will add "hello" to file.  if you do echo "hello world" > file, it overwrite the file. 

| reads from variable and >> reads from a file?

21. bash is a language!
a. bash files start with #!/usr/bin python   #is "shbang", ! is bang. bash files have it so linux will know it's bash 
b.python script will start with python. 

22. Alias is your own shortcut
export "$PATH:/new" to add new aliases?
.bash_alias??

find the file_path of the executable, then 
vim ~/.bashrc
alias foxit='/home/luigi/Foxit/FoxitReader'




c


14. environment variables 
    definition: when a shell session starts, a process will gather these variables. 
    1. environment variables will be inherited from child processes and shell sessions, shell variables do not.
       see environment variables:
            $printenv | grep CASE_SENSITIVE_NAME
            $printenv | less
            $echo $VAR_NAME
       
       see shell variables:
            set | less
            
    2. All cap letters
    3. Defining environment variables: 
        a. with spaces inside: KEY="value with spaces"
        b. multiple values: KEY=value1:value2:...
        
    4. getting a specific variable's value:
        $printenv SHELL
        
    5. Modifying env variables
        a. export nombre="Rico", so this sets an environment variable (export marks this line for this process and the sub processes, then you can see the variable in printenv VAR).
        but you cannot set the environment variable on a parent process this way. 
        
        b. $ is to substitute
        
    6. Writing to env variables
        a. login vs non-login sessions, interactive vs non-interactive sessions
            log in is thru SSH ?? non-login is thru
            interactive is a shell session that's attached to a terminal. Non-interactive is like a script running from command line
            e.g, A normal session that begins with SSH is usually an interactive login shell. 
        b. login, interactive sessions read from
            ~/.bash_profile, ~/.bash_login, and ~/.profile 
                But most Linux distributions source the non-login files!so we can edit stuff in the ~/.bashrc
                
            non-login interactive sessions read from
            ~/.bashrc
        
        c. 
            1. vim ./bashrc
            2. Place export VARNAME = value anywhere, as long as not in a for loop or in the middle of another command. 
            3. close your shell or force reloading environment variables
                    $source ~/.bashrc
        
            
                 
    7. common variables
        2. OLDPWD: used for cd -
        4. PATH: list of directories to search a command in
        
        
a. printenv PATH.

PATH:
a. . is not on your path.   you need to do ./something to run "something" in the current directory. Otherwise bash will find "something" in PATH.  
b. export PATH = "$PATH:/new-place"?
 
 Bash is very serious about spaces. 
 
 

15. Directory is also a file
a file is used by one user and one group (users make a group)
 a. whoami, groups are commands for you to see your identity. sudo makes you a group. 
 b. what is adm?

16.ls -l is to see file permissions
drwxr-xrwx   d means directory. r is read, w is write,x is to execute. user|group|other (other ppl on the computer can read the file. ).
	2 ways to change file permission: 1 is to have permission, 0 is not. 
chmod 755 (each number is binary representation of rwx combination.), is common to set python script.

17. root user can change, read files that they don't have the permission. 
sudo makes you a temporary root user.
if you cannot run an executable using root, you can change its x status and then run it. when you have an external device, you need sudo because root account claims root. 

18. file system
/dev/sda is a file, which is a hard driver. 
mount??

19.  change system name (right next to $.) sudo hostnamectl set-hostname <name>         
20. stdin: reading input 
stdout: printf
grep: lets you search for strings. once it starts running, it will start searching. 
pipe: from one program to another. one program that reads from stdin can take pipe as input, and if it accepts output for stdout, it can send into a pipe.
eg.,  ls |grep Document, to search Document in the string from ls.
	echo "hello world" >>file    so it will add "hello" to file.  if you do echo "hello world" > file, it overwrite the file. 

| reads from variable and >> reads from a file?

21. bash is a language!
a. bash files start with #!/usr/bin python   #is "shbang", ! is bang. bash files have it so linux will know it's bash 
b.python script will start with python. 

22. Alias is your own shortcut
export "$PATH:/new" to add new aliases?
.bash_alias??

find the file_path of the executable, then 
vim ~/.bashrc
alias foxit='/home/luigi/Foxit/FoxitReader'

    
Assignment. backing up your work .inputrc tells shell how to interpret inputs, such as key strokes.  



19.  change system name (right next to $.) sudo hostnamectl set-hostname <name>         
20. stdin: reading input 
stdout: printf
grep: lets you search for strings. once it starts running, it will start searching. 
pipe: from one program to another. one program that reads from stdin can take pipe as input, and if it accepts output for stdout, it can send into a pipe.
eg.,  ls |grep Document, to search Document in the string from ls.
	echo "hello world" >>file    so it will add "hello" to file.  if you do echo "hello world" > file, it overwrite the file. 


20. emac style navigation:
    1. h for help, q for quit


 
## Common Commands
1. unzip
    - tar.gz: tar -xf archive.tar.gz
2. Reloading a bash file
    -  . ~/.bashrc
3. **tree command**: generates a tree!
 - sudo apt install tree
 - tree -a directory
 
4. append a command to a file
``` echo "source ~/catkin_ws/devel/setup.bash" >> ~/.bashrc ```
5. create a file: ```touch file.py```
6. tail, head: show the first ones
7. rsync: copy files to ssh computer's folders root folder and above, you don't have access to other folders.

### Process
    It allocates process and time. 
    ctrl + z: put process in sleep, and it's still in memory. 
    foreground, background:  1. check jobs(or ps, which is to see all processes ), top (you can sort by CPU using top!). 2. fg %PID - foreground a job 3. bg % 
PID (Background), differences??

	ctrl+c, to kill a processes, quit. it sends a signal to kernel?
	M-t, M here is Alt
	c-\ is to kill a foreground process. 
	
	
## USB
1. check if something has been mounted
 
### udev rules
1. Turn on the udevadm monitor 
```
$ su
# udevadm monitor
```

- Udev rule? TODO
```
SUBSYSTEMS=="usb", ACTION=="add", ATTRS{idVendor}=="06c2", ATTRS{idProduct}=="00[3-a][0-f]", MODE ="666"
```
once you copy the udev rules to /etc/udev/rules.d, your usb device will be recognized. 

- reload rules
```sudo udevadm control --reload-rules``` 

## Vim 
1. search: 
 - from line a to line b:
		:a,bs/foo/bar/g
 - case insensive: 
 /\c something	

2. File navigation: 
    1. go back to previous file: ctrl ^
    2. with local .vimrc: move cursor to a file name, then type gf. 
    
3. Auto-complete 
	1. rn we have installed clang auto-complete
	https://github.com/xavierd/clang_complete
	ctrl-p / ctrl-n	
	
	2. file path completion
	    you should do ctrl+x + ctrl+f, however we have configured in ~/.vimrc, so you can ctrl-p
    3. you complete me.
        a. you need to copy .vimrc to every root directory of a project
        b. I downloaded youcompleteme at ~/.vim/bundle
        c. I modified ~/.vimrc for you complete me.
        d. I added .ycm_extra_conf.py in  ~/.vim/bundle/YouCompleteMe  
## Terminal
1. C-r is cumbersome and prefer to use the arrow keys to search through history based on what I've started typing. in ~/.inputrc add the following lines:
```
    "\e[A":history-search-backward
    "\e[B":history-search-forward
    Restart bash to apply the changes.
```
Assignment. backing up your work .inputrc tells shell how to interpret inputs, such as key strokes.  

### Tmux Specific
1. ctrl +b +%(horizontal), "(vertical), arrow (navigation), x (kill) 

## SSH
1. ```rsync -av --delete arm_install/ student@turtlebotX:/home/student/install``` delete will delete the original content in the folder. Con mucho cuidado! 
2. How to become a root user
3. see last login ip address: ${SSH_CLIENT}
    - check port: grep -i port /etc/ssh/sshd_config
    - specify port: rsync -e 'ssh -p PORT_NUM' -av...
```
sudo -i
passwd
```
 - check existing users on this system ```cut –d: –f1 /etc/passwd```
 - add an existing user as sudo: $ usermod -aG sudo User_name (you still need password once!)
 - if you do not want to put in password for anything (but you still need the sudo keyword)
    1. edit /etc/sudoer: you have to use ```sudo visudo```
    2. edit ```%sudo ALL=(ALL:ALL) NOPASSWD:ALL```
4. sshfs
 - log on to the remote machine thru ssh. You are going to mount a directory on the remote machine to your local machine's directory. So these two folders can be in sync. 
 - Mount the remote machine onto your own computer's directory
sshfs -p 1337 ricojia@10.120.224.176:/ABSOLUTE_DIRECTORY_PATH_ON_YOUR_COMPUTER /ABSOLUTE_PATH_ON-REMOTE-MACHINE
  1. 1137 is the ssh port number of our computer, this is essential. Also, check your computer's IP address in 3 above.  
  2. your IP address might be able to change? 
 - Unmount sshfs
     ```fusermount -u /home/ricojia/gym-delta-robot-trampoline```
  
 
## Random
1. different distros have different package managers
2. do .bak to back up your stuff
### GPU
1. See Process: nvidia-smi
If multiple GPUs are not available, use another one. 

# ---------------------------------------------------------------------------- Docker ----------------------------------------------------------------------------
## Basics
1. Motivation: so many operating systems to update. docker is a process that runs separately on your system, it has its own file system, network. If you don't set a port to connect to it, you won;t get it. 
 - Technology: emulates CPU usage, RAM of an operating system, by taking slices of the existing operating system. Then, you install software in designated places. The area of the docker is called **"sandbox"**. 
 - Docker vs Virtualization: 
  1.Docker is a parent process that spans child processes, with cache loaders, cache manager, etc. the kernel space is the same for Linux containers. So the docker will just contain the required User space files to a specific distro. Also, you can run Linux dockers on windows, but currently not windows dockers on Linux. 

 2. virtualization fakes the entire operating system, which needs the a lot of disk space and processing power.   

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
#　----------------------------------------------------------------------------　VCS ----------------------------------------------------------------------------
1. it's a great tool for installing dependencies. 
2. for public repos, you can do ``` vcs import --input https://github.com/omnid/${project}/raw/master/${project}.${use_ssh}.repo ``` else, you download yaml file, then ```vcs import --input PATH_TO_FILE```


