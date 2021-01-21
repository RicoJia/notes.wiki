## Intro
- Learn a bit of vim every week! It does take a long time to command. Practice lots. 
- Vim introduces mode, cuz a key can only function in a certain way: normal, insert, visual (highlight). 
- vimtutor
- Use hjkl first
- **Motion and operator: in dw, d is operator, w is motion.**
- There's also count: Count+operator+motion, or operator + count+ motion, **READ THE COMMANDS OUT LOUD WILL HELP typing!**
 
# Basic Operations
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
    - **3dx: delete 3 chars, 3 dw, delete 3 words**w
- undo
    - u is to undo a single thing
    - **U is to undo everything on that line**
- put & yank
    - y (copy) is yank
        - "word." is actually two words, . is a separate word.
        - you can do y2w to yank two lines
    - P is put
    - -e means edit, that's the edit mode. 

- replace
    - **r: replace a single character**, R is to replace multiple char 
- **change, delete and get into the insertion mode, c**
    - ce: change everthing from this char, to the end of the word    
    - c$, c3w ...
    ```
- **Cool tricks**
    - execute external bash commands in vim**
        - ```:!COMMANDS``` : means type in a command, ! means an external command. 
    - save as
        - :w FILENAME     
    - Visual Mode
        - Save a block in visual mode: 
            ```shell script
            - select using v
            - enter :w FiLENAME #u will see <,>yank, that just means "block"
            ```
        - v, then do 3j to select 3 lines down
    - "Read/Retrieve": -r
        - ```shell script
            1. -r FILE_NAME #paste everything in FILE_NAME to the cursor position
            2. -r !ls       # pase everything from the external command over here, GREAT FOR REPORT!!
          ```  
## Advanced 
- Cursor navigation: 
    - **use ctrl-g, u can see the current line number** if you don't see it
    ```shell script
      edit /etc/vimrc
      Changed set nocompatible ---> set compatible
    ```
    - jumps ctrl-o, ctrl-I (??)
    - going down the end of a line:    ```$, j```
    - parenthese matching, once u r on a parenthese, hit %, you find the other matching parenthese.
    - gg is ceiling, G is ground (bottom of file)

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
        
- File navigation
    1. go back to previous file: ctrl ^
    2. with local .vimrc: move cursor to a file name, then type gf. 
    3. **if you want to switch window, ```C-W W```; quit the window is just ```:q```** 
       
    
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
- Example 
    ```shell script
     get vundle: plugin manager. Get that!  
    ```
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
- Caveats
    - vim has default .vimrc, even if it's deleted
