## Bash Commands
 1. Intro
    - text editors are not word processors, like word, because word will introduce additional formatting, e.g, "" turned into curly
    "". 
    - Motivation: if there's a list of tasks that you need to do in the future but rarely do, put them in a script, 
    like Matt's dockint. 
    - It's fast to develop, despite a bit slower than C++ project. __
 2. Basic command
    - whereis show the binary file of a command
    - less: see what's in a file without text editor. 
    - whoami: prints user ID
    - groups: see all groups of user on your computer. 
    - id: UID, current groups, other groups. 
    - su USER_NAME: switch to a different user? How to create a different user on Linux? 
    - echo THINGS_YOU_WANT_TO_WRITE >> file
 
 3. System commands: **many of these can be found in man bash**
    - hostname: name of the machine. like username @ hostname 
    - uptime
    - date: date and time
    - date %F%N # date %F%N to get the current date
    - basename: strips off the last portion of a string; dirname: strips off the directory portion of a string. 
        - $(dirname ${0}), $() is also called command substitution
        - \# expands to the number of arguments. 
	- $(pwd): pwd is a command. 
	- watch: trying to run command at an interval ```watch -n INTERVAL_IN_SECONDS COMMAND```
   
 4. Interesting tools & tricks
    - !v is the most recent command starting with a v. Called "event designator"
    - !! last executed command. 
    - !$: here !$ is an event designator. **$ copies the last argument of the last command and puts it here** E.g, 
        ```shell script
          cat FILE
          ls -l !$  #!$ is FILE here.  
        ```
        - ```cat file1 >> file2 (file direction)``` will append to file2
        - ```cat file1 > file2 (file direction)``` will overwrite to file2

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
    - zip & unzip
        - tar.gz: tar -xf archive.tar.gz (tar means "tape archive"). 
            1. Natively, the archive is not compressed.
            2. Also, you may need sudo.    
            3. It removes absolute path and keeps only the relative parts within the archive. So you can extract the file  without
            overwriting the original file. 
            4. Old syntax: ```tar xvzf .... ```instead of ```tar -xvzf```, but this old style is rigid. with hyphen, you can do ``` tar -f FILE_NAME -c```
            5. flags
            - f means file name (so it's a must)
            - c is to create an archive
            - t means to list, v means verbose, 
            - x means extract an archive. **BE CAREFUL, THIS OVERWRITES FILES WITHOUT ASKING FOR PERMISSION**
            - z is to work with gz, **including compressing or uncompressing files in tar** 
            - gz means to compress it. you can do ```gzip TAR_FILE``` 
            - gunzip means to uncompress it. Or some ppl name it .tgz
            - -P means allows absolute path in file name. 
            
    - Reloading a bash file
        -  . ~/.bashrc
    - **tree command**: generates a tree!
        - sudo apt install tree
        - tree -a directory
        - ```tree -I ".pyc"``` #ignore pyc    
        - rsync: copy files to ssh computer's folders root folder and above, you don't have access to other folders.
    - du FILE: estimate file memory size
	- curl
		```-s means silent, hids progress bar, etc. ```
  - ```sudo dmidecode -t system | grep Serial``` serial number
    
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

### Misc     
- \ is the to switch lines
- "" "" vs ' '
    - strings are enclosed in "" (expand variables), or '' (print exactly what's in the '', everything inside '' will be treated as one)
    - bash will just find proximate ' ' and " "   
    - **'' keeps whole strings intact, whereas " " will let bash evaluate them first. So if you do "{print $2}", then bash will evaluate
    $2 before the string gets passed into awk!**
    
- Read Manpage: 
    - ... means you can have multiple of these
    - [] is optional, no [] means not optional. 
    - always read help or man page, see if **there's any dependency on configuration files. Some of these settings might be different**
    - [+FORMAT] means you should include "+"
    - exit returns the return status of the last command
- random number in [0, 2^16, 65536]: ${RANDOM}
    - You can also use *sum as well. These sums represent the Hex sum of a huge chunk of data, so the integrity of download can be checked. Sha1sum, sha256sum, etc. Usage: sha1sum file. **Man page said it can be used to read a file or stdin. So it's compatible with pipe. Most commands are like this too!**
    - You can "chain" pipeline: $(date +%s | sha1sum | sha256sum)
    - say you have defined S="asdfaqwer": 
       - echo "$S" | fold -w1 | shuf | head -C1 : fold is to squeeze an input string into 1 byte, shuf is to "shuffle them", head-C1 is to output the string. 
    - system log: log hardware events. you can add to it by ```logger -t tag_name "msg"```. 
- Networking
    - netstat: shows ports, like TCP, UDP ports . Use netstat -nutl | grep -Ev "FIRST LINE"
- run a string as a command: 
    ```eval $STRING```
    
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
    - ${#} number of arguments

3. $PATH: lists for searching for commands. Not the same for every computer.
    - The way to check which file is executed for a command is: ```which COMMAND``` , this is the first file on $PATH
    - You can add a custom command by adding to /usr/local/bin. This will have a higher priviledge than /usr/bin. 
        - Check all matching files for a command: ```which -a``` or ```type -a```, they will check $PATH
        - If you delete the file, then bash might put this in a hashed location, which means you need to manually forget all hashed locations. 
    - "A B C": Pass in multiple words as one input 
        - $@ vs $*: **With double quotation marks**, first gives you a list of inputs (starting from the first argument), the latter gives you the all inputs as one input. **Without "" they are the same**
    - shift: shift all positional arguments down by 1, and takes out the first positional argument.
        ``` shift x #shift x arguments```
4. Redirection, works with STDIN, STDOUT, files: 
   - **> works with all commands and overwrites the file**,  like echo SOMETHING > FILE. A pipe redirects output from&to a command, not to a file. 
        - \>> is to append to the new file
   - **read LINE < File or ${VAR}** # new line will stop it, so reads only one line  
   - 2>&1: makes STDERR become STDOUT (see file descriptors). 
        - 2> means directing STDERR in the output , & means using a file descriptor instead of a file name. 2>&1 forces 2 to become 1
        - ```COMMAND_YIELDS_ERROR | cat``` #this will not pipe STDERR msg to cat, so you need to convert this into STDOUT,　 
      ```COMMAND_YIELDS_ERROR　2>&1 | cat or COMMAND_YIELDS_ERROR |& cat```　　**cat does not take in STDERR, so  &> or |& redirects both. **
        - STDOUT, STDERR 分流: COMMAND 2>>FILE1 1>>FILE2
        - **if you're bugged by errors like "Permission denied, use 2>/dev/null" to make them disappear**
    - ```echo "SOMETHING" >/dev/stderr``` prints something as stderr. 
        - or ```echo "SOMETHING" >&2```
   - redirect to the "blackhole": /dev/null. This will only return a new line char. 
   - \>> doesn't work with sudo: 
    ```shell script
       sudo echo "SOMETHING" >> /etc/hosts #sudo is on echo, not on /etc/hosts
       echo "SOMETHING" | sudo tee -a /etc/hosts   #use tee instead
    ```
5. **getopts**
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
     - ${OPTIND}: index of the **next argument to be read, starting at 1**.
      
6. **sed** (Stream Editor)
    - Stream could be: text from one process to another thru pipe; one file to another thru redirect; one device to another. 
    Standard input is standard input stream
    - It is used to edit streams such as removing lines, making substitutions, like Macros in Vim. However, it does not require
    someone to start vim!
    - basic uses
        - replace: sed 's/SEARCH/REPLACE/FLAGS'
            - / is delimiter. Between the delimiters is regex. 
            - Flags: with no flags, the first occurence of a word will be replaced.
                - If you want to replace all strings, you need:
                ``` sed 's/SEARCH/REPLACE/g' #g means global```  
                - or if you want to replace the 2nd occurance: 
                ```sed 's/REPLACE/SEARCH/2'```
                - **i means case-insensitive** so ```sed 's/SEARCH/REPLACE/ig'``` means case insensitive and global. 
                - w means to write to a new file, with only the modified lines: 
                ```sed 's/SEARCH/REPLACE/igw NEW_FILE_NAME' #```
            - -in place editing, since sed itself does not modify the original file. Also supply a suffix to make a backup copy
            ```sed -i.bak 's/REPLACE/SEARCH/ig' #.bak is the suffix, no spacing here.```  
            - escape chars: if you want to replace ``` /home/etc``` with ```/lol/looll```, since / is already a delimiter, 
            you need to escape /. There are 2 options:
                1. use \ to escape
                    ``` echo "/home/etc" | sed 's/\/home\/etc/\/lol\/loool/```
                2. use a different delimiter, right after s. / is just the default delimiter here.  
                    ``` echo "/home/etc | sed `s#/home/etc#/lol/lool#`"```
        - Delete lines
            - ```sed '/SEARCH/d FILE'``` Basic usage. You can also use this to remove comments, and empty lines: 
            ``` sed '/^#/d' FILE #remove comments```, ```sed '/^$/d' FILE   #remove empty lines```
        - execute multiple sed at a time
            - ```sed '/^#/d ; /^$/d' FILE```
            - use -e for each command
            - use a script with all the commands
                ```shell script
                  echo "/^#/d" >> commands.sed
                  echo "/^$/d" >> commands.sed
                  sed -f commands.sed
                ```
        - Address range
            ```shell script
               sed 'START,END s/dwight/rico' FILE  #START, END can be a line number, or regex that the start line contains
            ```
    - Pipes
        - Programs after pipes are run in their own shell, so changes to variables will be local to the sub-shell. 
            e.g, ```echo "1 2" | read A B; echo "${A} ${B}" ``` , after ; , pipe ends. So A, B do not get returned to the parent shell. 
            ```echo "1  2" | {read A B; echo "${A} {B}"} ```
    - {} vs ()
        - These are keywords
        - {} will make code blocks run in the current shell (the shell you're using), while () will run in a sub-shell     
7. replace using ```tr```: 
  - ```tr -s 'CHAR' \\012```
  - ```\\012``` means '\n'

### Math 
 - integer math $(())
    ```$((VAR + 1))```
 - floating point: python -c "print 4.0/5.0"
    ```
        function float_eval(){
            local FLOAT="$(echo "scale=2; $*" | bc -q 2>/dev/null)"
            echo ${FLOAT}
        }
        res=$(float_eval $NUM1)
        echo "the result is ${res}"
    ```
   - ++ only works with integer, not with floating point. 
   - In some other languages, you may use let or expr 
   
### Find
1. grep, vim can use regex. **when you search in vim, DO NOT enter space, if there's no spacing.**. When using grep, do grep -E, so we're making sure to use extended regex.  
    - grep 'asdf dsfa', if you have space, there must be ' '
    - grep '134 asd' will still give you a match like '134 asd asdfas'
    - if you want to find an exact match, use ```grep '^134 asd$'``` 
    - ```grep -v 'SOMETHING YOU DON"T WANT TO SEE' ```  #-v is to print everything but
    - The line is the basic unit here: line matches the pattern will be displayed here.  
    - ```grep KEYWORD file```: searches KEYWORD in file
    - ```grep -A 10``` is to show the following 10 lines 
2. regex commands
    - ^a means line begin with a.  
    - a\{3} means 3 consecutive a.
    - t$ means line ends with t
    - extended regex: 
        ```grep -E 'SOMETHING|Or_Anotherthing'```
    - ```grep -A3 some_word```: 3 lines after the matching line of grep.  
    - ```grep -i``` case insensitive. By default grep is case sensitive
    - for docs, pipe them into less, aka a (pager): can do searches, etc. 
        
### Word Processing
 - **Basic concept**: cut, awk both separates a file line by line, according to delimiters
    ```shell script
     #"one,two,three" becomes field_1 field_2 field_3 ... 
    ```
 - cut: gets a range of char of each line
    ```shell script
       printf "12345\n67890" | cut -c 2  #prints 2,7 on two lines
       printf "12345\n67890" | cut -c 1,2  #prints 1,2; 6,7 on two lines
       printf "12345\n67890" | cut -c 2-4  #prints 2,3,4;7,8,9 on two lines
       printf "12345\n67890" | cut -c 2-  #prints 2,3,4,5; 7,8,9,0 on two lines
       cut -c 1 FILE_NAME 
   ```
    - printf and echo -e are pretty much the same
    - UTF-8 chars takes up multiple bytes
    - delimiter, \ is by default a line continuation char
        ```shell script
          echo -e "1\t2\t3" | cut -f 2  #prints 2, \t is tab witn echo -e
          echo -e "1,2,3" | cut -d ',' -f 2 #delimiter is ,; it can work with csv file as well (see info)
      
      
      cut -d ',' -f 1 --output-delimiter='' test.csv
      cut -d ',' -f 1- --output-delimiter=' ' test.csv
    - **One Drawback is that you can only have a single-char delimiter!! which leads you to awk** 
    - csv is separated by commas
        ``` shell script
           echo "1,2,3" >> test.csv
           echo "4,5,6" >> test.csv
           cut -d ',' -f 1,2 test.csv #prints 1,2; 4,5, note that the original delimiter is still there. 
           cut -d ',' -f 1,2 --output-delimiter='*'     #prints 1*2;4*5
        ```
 - awk
    - Motivation: cut cannot handle delimiters with multiple chars
    - basic usage: 
        - ```$awk '{print $1}'```  print the first "column" of the whole sentence, before space
        - ```echo "1,2,3" | awk -F ',' '{print $2"  ,"$3'}' # field_1, field_2, field_3```    
        - ',' is the delimiter, {} is actions, "   ," is what to print instead of the input delimiter. 
        - Natively, cut keeps the delimiters, but awk prints spacing.  
    - ```echo "1,2,3" | awk -F ',' '{print $NF}'```   # NF gives the last column
    - ```echo "1,2,3" | awk -F ',' '{print $(NF-1)}'```   # you can do simple math here as well
    - awk is really good at different white spacing, and it thinks spacing is just one space, like
        ```shell script
        1 2 3
        1    2 3
      awk '${print $1, $2}'#will print 
      1 2 3
      1 2 3
      ``` 
 
 - Sort
    - -n for numbers, by default, it's by the first number before space 
    - -r for reverse
    - -h for sorting human readable inputs, i.e, reads K, M,G ...
        ```shell script
          du -h DIRECTORY | sort -h   #if you use -n it's not gonna work
    - -u unique entries, no repetition
    - -k and -t 
        ```shell script
          echo -e "4,3,2,1\n9,8,7,6" | sort -t ',' -k 1 #sort knows delimiter is , and we sort by the 1st field 
        ```
 - Uniq: how many input items are unique? 
    - **uniq alone needs input to be sorted**     
    - -c count how many are unique. 
 - wc: word count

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
  - Basics
    ```shell 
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
  - one-line: ```if ps aux | grep some_proces[s] > /tmp/test.txt; then echo 1; else echo 0; fi```
    - **each line must terminated by newline or semi-colon**
    - then, else do not need ```;```. 
  - elif also needs ```[[ ]]```

      
- Conditional, if  
    ```shell script
       if [[ "${UID}" -eq 0 ]]
               1. **you need spacing after if, before [[. ]]**. 
               2. **"" is used whenever the variable might contain space or is empty. This way, the entire thing is treated as a single argument** Else, the string might be broken into many. 
               3. -eq for equal, = for comparing strings, == is for bash only. -ne is not equal. != for strings.
                  - **spacing matters, else it won't evaluate properly!!**
                  -le is less than or equal to
               4. **You also need space for -eq, so it is a separate word.**
               5. UID is 0 if you execute the script as root, UID is a **shell built-in variable, not an environment variable**.  
               6. [[ is a **bash-only keyword. old way is [**
       then     **this will be executed as long as the exit code of if is 0. So be careful with what\'s inside [[** 
           echo "You're root. start installing software."
       else     #**/newline is a command separate, same as ;**
        echo "You're not root"
       fi        #remember to close   
   ```
  - **\[[ \]] is an alias for test, a shell built-in command. So it's equivalent to having 3 arguments ```test ${VAR} == 'B', ```test ${VAR}=='B'``` is not**
  - read -p VARNAME1 VARNAME2 #reading variables from stdin. 
    - read values into variables
        ```
            echo "1 2" | while read VAR_A VAR_B
            do 
                ...
            done 
        ```
  - $? is a special operator, returns the execute status of the most recent command. it may return > 1. 
  - **This is  in help test**
      - if [[ -f FILENAME ]]   #check if file exits (regular type), 
      - if[[ -e "/home/ricojia"]], -e means if a file exists, regardless of type (socket, node, directory, etc.)
      - -d means if a directory exists. 
- if [[ A ]] || [B] is or, && 
    
- for loop
    ```shell script
      for VARIABLE IN 1,2,3   #or for VARIABLE in {a..b}
      do 
        COMMAND
      done 
    ```
    - for loop in one line: ```for i in 1; do (); done```

- while loop
    ```shell script
      while CONTROL_COMMAND   #CONTROL_COMMAND can be anything that returns true/false, 
      do 
        do_something
      done 
    ```
  
### help 
- every shell command has help on it. like ```help COMMAND```. 
    - some commands are not shell built-in, like uptime (they might be random shell scripts, programs, stored in /usr/bin/whatever). 
    - Check if a command is shell command use ```type -a COMMAND``` 
    - You need man COMMAND for that.   
- Search for a command
    1. The most common one is ``` type -a ```
    2. But if type -a cannot find a command, do ``` which COMMAND```, **this searches $PATH**. 
    3. if $PATH does not have the command, do ```locate COMMAND```. 
        - **locate searches index generated by updatedb, which is run everyday periodically**
        - locate doesn't necessarily give you the most updated info, but it's fast    
        - **locate respects the sudo priviledges, so you need sudo to see the hidden ones.**
    4. you might need **find, which searches the sub-directories under a given path in real time, slower**
        - find PATH -name userdel

### Common Small Tasks
- read everyline of a file
	```shell_script
		for F in $(cat FILE_PATH) ; do
			something 
		done
	```
- go thru all file names in a directory 
	```shell_script
		for i in $(ls $(pwd)/boost) ; do 
		done
	```
- Add things to an array and read the array
	```shell_script
		arr=("a" "b")
		arr+=("x")
		for t in ${arr[@]} ; do	#[@] means all array elements. 
			t	#is an element of the array
		done 
		for i in ${!arr[@]}; do now i is the elements
			done 
	```
- export lines matching certain pattern to a file: ```grep -o "PATTERN" FILE_NAME > another_file```

### General tips
- Avoid using pwd, since pwd might be different as you navigate. Use $(dirname $(realpath ${0})) as much as possible
	- realpath is used here to get the absolute path. 
- Map out all the direcotries, avoid using relative paths. ls
- Avoid hard code the version numbers. major, minor, patch
         
