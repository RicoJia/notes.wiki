# Vim 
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
