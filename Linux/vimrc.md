### Basic Operations
- source it: ```:so % #so means source, % means this file``` 
- ```help usr_05.txt    #useful user manual for vimrc```
- settings 
- clipboard: if 
	- set clipboard = unmmaped 
	- If this doesn't work for u, download ```vim-gtk``` and vim-gnome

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
- I/O
	- set VAR? to get the status of the variable. 

### Syntax (refer to this when necessary)
- nmap <C-f> :NERDTreeToggle<CR>: so you can run C-f directly on vim. 
- \<C-S-v> and \<C-v> are really the same. 
- let is used to set variables
	- let VAR='\<Enter>'
	- let VAR='\<c-t>' #this is for mapping certain keys
- <Leader> means backslash
- :verbose nmap <binding>... this helps debug keybindings!!
- <Left> determine the default position of cursor, from the end of line  ```nnoremap <Leader>r :%s///g<Left><Left><Left>```
- call a function on an event
	- autocmd QuitPre * exec 'FloatermKill!' 
		- exec means to call the plugin command
		- QuitPre is quite useful
	- autocmd QuitPre * call VIM_COMMAND
- | is command separator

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
                
               
            
       
