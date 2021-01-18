# Vim 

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
    - A is for append
    - I is to insert at the beginning of line
- Delete d, gets stored in the "bin register":
    - dw: delete word, at the beginning, including the space
    - **d$: delete everything from the cursor till the end, $ is regex**  
    - **de: delete will the end of word, not including space**
    - db: delete until the beginning of the word
    - **3dx: delete 3 chars, 3 dw, delete 3 words**
- undo
    - u is to undo a single thing
    - **U is to undo everything on that line**
- put
    - P is put
- replace
    - **r: replace a single character**
- **change, delete and get into the insertion mode, c**
    - ce: change everthing from this char, to the end of the word    
    - c$, c3w ...
    

    ```
  
## Advanced 
- Cursor navigation: 
    - **use ctrl-g, u can see the current line number** if you don't see it
    ```shell script
      edit /etc/vimrc
      Changed set nocompatible ---> set compatible
    ```
    - jumps ctrl-o, ctrl-I (??)
    - parenthese matching, once u r on a parenthese, hit %, you find the other matching parenthese.
    - gg is ceiling, G is ground (bottom of file)

**- Substitute:**
    - ```:s/old/new/g```    replace in the same line, globally, else, only the first occurence will be subed 
    - ```:a,bs/foo/bar/g``` from line a to line b:
    - ``` :%s/old/new/g```  sub in the whole file
        - ```:%s/old/new/gc```  sub in the whole file and prompts the user. 

**- Search:**
    - / for forward search, / for backward search
    - case insensive: ```/\c something```	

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
