## Intro
- Learn a bit of vim every week! It does take a long time to command. Practice lots. 
    - Vi is for "visual", vim = Vi + improved. Tailored for Unix systems, and actually vim starts when we start vi. 
    - Even more ubiquitous than emacs or nano
- Vim introduces mode, cuz a key can only function in a certain way: normal, insert, visual (highlight). 
- vimtutor
- Think in vim
    - Use hjkl first
    - **Motion and operator: in dw, d is operator, w is motion.**
    - There's also count: Count+operator+motion, or operator + count+ motion, like 3D means delete from current cursor 3 times
    - **READ THE COMMANDS OUT LOUD WILL HELP typing!**
    - use . for repeated action
    - You will see a lot of e vs E, b vs B, the key difference is **caps think a word is surrounded by whitespace, while small letters can be surrounded by chars**
- Terminology
    - ^f means C-f

## Basic Concepts
- Registers: storage locations for yanking
	- use ```:reg```, you can see what's in the register
		- ```:reg z``` is to see the z register
	- There are numbered registers 1,2,3.. and registers with chars. 
		- ```"add``` means to store the line into reg a
		- ```"Add``` means to append to a register
		- black hole register: _
		- "" stores the most recently deleted regs
		- ```"0p``` means to put from the 0 register, which is the most recent. 

## Basic Operations
[Good cheatsheet](https://vim.rtorr.com/): try to practice!!
- x for cutting char
- Insert
    - A is for append at the end of the line, a appends at the end of a char
    - I is to insert at the beginning of line
- Delete d, gets stored in the "bin register":
    - dw: delete word, at the beginning, including the space
    - **d$: delete everything from the cursor till the end, $ is regex**  
    - **de: delete will the end of word, not including space**
    - db: delete until the beginning of the word
    - **3dx: delete 3 chars, 3 dw, delete 3 words**
        - 3dd is to delete 3 lines. 3D is to delete 3 lines from the current cursor. it means **do dd 3 times**
        - ** Hold down x will delete like backspace!!**
    - **di"** delete inside quotes. 
    - **D delete from the cursor to the end of the line**
- undo
    - u is to undo a single thing
    - **U is to undo everything on that line**
- put & yank
    - y (copy) is yank
        - "word." is actually two words, . is a separate word.
        - you can do y2w to yank two lines
        - cut is saved onto a "register", like a clipboard.  
    - P is put
    - -e means edit, that's the edit mode. 
    - ge, previous word
- replace (mode)
    - **r: replace a single character**, R is to replace multiple char, (also the replace mode)
    - **s: delete the current char and insert**
- **change, delete and get into the insertion mode, c**
    - ce: change everthing from this char, to the end of the word    
    - c$, c3w ...
    ```
- **Cool tricks**
	- ```bcw```: delete the current word and insert
		- cc, deletes a whole line of text
		- C, deletes the second half of the line
	- ~ switches cases!
		- g~w, g~$ ... g means group, so you can switch cases here. 
		- GUW ... IS TO USE UPPER CASE
		- GUU is to make the entire line uppercase
		- guu is to make everything lowercase
	- J means join lines.  

    - execute external bash commands in vim**
        - ```:!COMMANDS``` : means type in a command, ! means an external command. 
	- exchange chars: ```xc```
	- Insert 80 * in a row: ```80I *```
		- 80* in a column: ```80O *```
    - save as
        - :w FILENAME     
    - Visual Mode
        - Save a block in visual mode: 
            ```shell script
            - select using v
            - enter :w FiLENAME #u will see <,>yank, that just means "block"
            ```
        - v, then do 3j to select 3 lines down
        - Execute normal mode command : 
            ```shell script
            : <,>,norm i# #Best way to insert comment #, Better than insert block, since it's faster
          ```
    - "Read/Retrieve": -r
        - ```shell script
            1. -r FILE_NAME #paste everything in FILE_NAME to the cursor position
            2. -r !ls       # pase everything from the external command over here, GREAT FOR REPORT!!
          ```  
- Indent and unindent: 
    ```shell script
    shift . # do this twice
    shift , # do this twice  
    get into visual mode, select lines, #indent a block of code
    shift . 
    
    gg
    =G  # proper indentation. BUT THERE MIGHT BE THINGS IT LEAVES OUT!!
  ```    
- Appearance
    - set ruler/noruler: you can see the line numbers.     
## Advanced 
- Cursor navigation: 
    - **use ctrl-g can see the current line number** if you don't see it
    ```shell script
      edit /etc/vimrc
      Changed set nocompatible ---> set compatible
    ```
    - jumps ctrl-o, ctrl-I (??)
    - going down the end of a line:    ```$, j```
    - parenthese matching, once u r on a parenthese, hit %, you find the other matching parenthese.
    - gg is ceiling, G is ground (bottom of file)
    - **File Scroll down: ```C-F, C_B```  for full pages, ```C-D, C-U``` for half page up and down**      
    - **H is head, M is the middle part, L is the lower part of the page.**
    - ^ means jumping to the first char of the line. 

- **Substitute:**
    - ```:s/old/new/g```    replace in the same line, globally, else, only the first occurence will be subed 
    - ```:a,bs/foo/bar/g``` from line a to line b:
    - ``` :%s/old/new/g```  sub in the whole file
        - ```:%s/old/new/gc```  sub in the whole file and prompts the user. 

- **Search:**
    - / for forward search, / for backward search
    - case insensive: 
        - ```/\c something```	
        - ```set ic #ic means ignore case```
    - set 
        - ```:set hls is   #high light search, incremental search```
        - ```:set nohls nois    #cancel high light search, incremental search```
    - f,t, (search for a char in the same line); F,T (searchf for previous char)
        - ; go to the next char  
    - ** * (shift 8) is to find all occurences of the word the current cursor points to. Then you can hit h.**
- File navigation
    1. go back to previous file: ctrl ^
    2. with local .vimrc: move cursor to a file name, then type gf. 
    3. **if you want to switch window, ```C-W W```; quit the window is just ```:q```** 
        - ```:vs   #vertical split. :vsplit```
        - ```C-W-P``` previous window
        - ```C-W-C```   Close the window
        - ```C-W-Direction```   hjkl, arrows, switch windows
        - ```C-W-O``` is to close all other windows? 
    4. Basic flow for buffer and windows
        ```shell script
          vim * 
          :ls   # see files in the current buffer
          :b ANOTHER_FILE 
          :wa   #save all files
          :b# # you are go to the last open file
          :b1 # the 1st item on the buffer. 
          :ls! #you can see hidden files as well
        ```
        - Windows
            ```shell script
            :vs.  #see all files in the split window   
            C-W-V #in normal command, create a vertically split window
            C_W-C - close the open window 
          ```    
        - By default, files created in buffer is not saved onto the disk yet. You have to save it.  
- Auto-complete 
	- rn we have installed [clang auto-complete](https://github.com/xavierd/clang_complete)
    	ctrl-p / ctrl-n	
    - Problems
        - You need C++17, [see here](https://stackoverflow.com/questions/65284572/your-c-compiler-does-not-fully-support-c17)
        - if ymcd server is down, [try this](https://vi.stackexchange.com/questions/26435/the-ycmd-server-shut-down-with-vim-8-1)
        - But you may need vim 8.1+, [see here](https://ubuntuhandbook.org/index.php/2019/12/install-vim-8-2-ubuntu-18-04-16-04-19-10/) 
	- file path completion
	    you should do ctrl+x + ctrl+f, however we have configured in ~/.vimrc, so you can ctrl-p
    - you complete me.
        a. you need to copy .vimrc to every root directory of a project
        b. I downloaded youcompleteme at ~/.vim/bundle
        c. I modified ~/.vimrc for you complete me.
        d. I added .ycm_extra_conf.py in  ~/.vim/bundle/YouCompleteMe  

## vimrc  
- Basics
    - source it: ```:so % #so means source, % means this file``` 
    - ```help usr_05.txt    #useful user manual for vimrc```
- settings 
    - non-compatible: not the original vi settings
    - file type: 
        - ```shell script  
          :filetype plugin indent on    #turn on file type detector, plugin (go detector, etc. )
          :filetype detect  #set to python
          set filetype?
          ```
    - syntax highlighting  
        - leader key
            ```
             https://medium.com/usevim/vim-101-what-is-the-leader-key-f2f5c1fa610f
            ```
    - :wa to write all files, save images
    
- **Syntax (refer to this when necessary)**
    - plug is for vimplug, similar to vundle
    - nmap <C-f> :NERDTreeToggle<CR>: so you can run C-f directly on vim. 
    - <C-S-v> and <C-v> are really the same. 
    - let is used to set variables
        - let VAR='<Enter>'
        - let VAR='<c-t>' #this is for mapping certain keys
    - <Leader> means backslash
    - :verbose nmap <binding>... this helps debug keybindings!!
    - <Left> determine the default position of cursor, from the end of line  ```nnoremap <Leader>r :%s///g<Left><Left><Left>```

- call a function on an event
	- autocmd QuitPre * exec 'FloatermKill!' 
		- exec means to call the plugin command
		- QuitPre is quite useful
	- autocmd QuitPre * call VIM_COMMAND


- References
    - [Remapping tutorial](https://vim.fandom.com/wiki/Alternative_tab_navigation)
    - good [youtube](https://www.youtube.com/watch?v=fP_ckZ30gbs)
        
### Plugins
- Vundle & vim-plug
    ```shell script
     get vundle: plugin manager. Get that!  
    vim plugin: curl -fLo ~/.vim/autoload/plug.vim --create-dirs   https://raw.githubusercontent.com/junegunn/vim-plug/master/plug.vim
    ```
    - Use vim-plug: 
        ```
        - add plug line, 
      
        - restart vim
        - PlugInstall
        - Remove the pluglin
      
        - restart vim
        - PlugClean
      
        - PlugUpdate    #update all plugins
        ```   
- vim has default .vimrc, even if it's deleted
- Plugins 
    - ag: - you need [silver searcher](https://github.com/ggreer/the_silver_searcher)
    - File Explorers (generate a new buffer for u)
        - netrw
            - Stores in buffer as a hidden buffer file
            - ```shell script
                :e .  #to see all files 
              d DIR_NAME  # make a new direcotry
              ```
        - I use nerdtree + ctrlp
            - ctrl+p is to search for a file, if there are so many of them. 
            - ctrl+t is to open file in ctrl + p
        - nerdtree 
            - Great references
                - [repo](https://github.com/preservim/nerdtree)
            - Nerd Tree List
                - - is enter nerd tree
                - **I've set up [auto start](https://github.com/preservim/nerdtree)**
                - m is to show list. You can create, delete files easily
                - **I've remapped ```F2``` as the quick way of opening/hiding nerd tree**
                - I is to see the hidden directories
                - q is to close the nerd tree window
            - File Nav
                - o is to open and close
                - x is to close the current node. 
            - Within a directory
                - P is root (current cwd)
                - p is the the parent directory
                - K is to jump to the top of the current list
                - J is the last node
                - U, u is to move tree root up a dir.
                - C is to select the current dir  
                - To move down a dir, do we need to s 
                - F toggle whether files are used. (you need to hit F again to re-enable it)
            - Help 
                - :help NERDTree-TOPIC
                
               
            
       
