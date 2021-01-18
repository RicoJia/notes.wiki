# Github_Notes

## Sample Workflows
- Pull Request, feature branch model  
    ```shell script
       - fork the repo on github.com
       - git clone the repo
       - git checkout -b NEW_BRANCH 
       - git add, git commit
       - git push origin NEW_BRANCH   #you can see you've pushed to a new branch
       - comapre and make pull request, so in the pull request tab, you can see it. # the owner can merge 
  #the pull request 
    ```
- Fix Bugs
    ```shell script
      - git diff BRANCH1 BRANCH2
      - Then go to your branch, check out the <<<<< ==== >>>> marked lines, Edit them
      - Add and commit
      - git checkout master
      - git merge some_branch --no-ff           #if no --no-ff, there will be no commits for pure addition. 
      - git branch -d devel 
      - git log --one line to simplify the output, see what commits there are
    ```
## Commands 
### Set up a Repo
- ```git remote add [name_of_your_remote] [name_of_your_new_branch]```
    - E.g, ```git remote add origin git@github.com:ME495-EmbeddedSystems/homework-2-RicoJia.git```
    - Use SSH instead of HTTPs so you always automatically push
- ```git push [name_of_your_new_remote] [url]```
-  ```git push origin --delete BRANCH_NAME```
    - Delete a branch remotely
- ```git ls-tree -r master --name-only```
    - list all files

### Update Repo
- ```git fetch```
    - Get update from remote to local branch, including all commits, but this doesn't update anything

- ```git merge```
    - ```git merge```  will merge try to merge the newest local commit, and the newest remote commit, 
    and you gotta solve merging conflicts. Then, a new commit is created
    ![](git_merge.svg)
    -  Merge two remote branches: 
       ```shell script
          git clone repo.git                         #you can download only one branch?? Well, check git branch -a to see all your options!! 
          git checkout destination_branch            #(could be a remote one, like origin/something, but just type the name after origin)
          git pull --allow_unrelated_histories repo.git branch_name
          commit all changes and push 
        ```
- ```git stash``` Should there be a merging conflict, 
    ```shell script
        git stash                                       #save your work aside for working on higher priority tasks. make sure everything is commited or stashed
        git stash list                                  #check out a list of stashes
        git stash apply stash@{0}                       #you can save the changes back to your branch
        git stash pop                                   #or you delete it.          
        git merge branchB                               #on branch B, merging branch A
   ```
- ```git pull``` pull all branches
    - ```git pull origin BRANCH```
    - git push is equivalent to ```git fetch REMOTE``` + ```git merge```
        - You can also ```git pull --rebase```, which shoves the local commits right after the remote commits. 
        **rebase is good for keeping a linear history** ![](git_pull_rebase.png)

### Status & Diff
- ```git status```
    - check out files that are added. It will show which 
- ```git diff ```
    - See differences you have made.
        - ```git diff BRANCH1 BRANCH2``` Compare two branches            
- ```git log``` 
            0. git show file_name                               show the file content    
            0.5. git log                                        show all commit history

- ```git show```                       
   
### Branching
- ```git branch -a ```
    - check all existing branches in your repo directory;  
    - \* means current branch; HEAD is the pointer pointing to your current branch
-  ```git branch -d branch_name``` 
    - deletes a local branch

## References
- [render latex](https://www.codecogs.com/latex/eqneditor.php):
    - Render it, and copy the url from a drop down menu

## Old Stuff

b. commit the branch (saves)
            3. git add filename                                 stage the new file. nothing being added right now but it's telling git that it's going to add something for commit]
	    3.5 git add -A 					stage all files/deleted files, better than git add .	
		
            4. git config --global user.name "name"             git needs your info
            git config --global user.email "email"           
            5. git commit -m "message"                          commit with a message. BE SURE IT's IN YOUR BRANCH!!
            IMPORTANT: git commit -a -m "message" saves all the hassle to git add and git commit!!
            5(Optional). git config --global core.editor "editor name"      edit the commit message 
        

h. Undo undesired changes:		https://docs.gitlab.com/ee/topics/git/numerous_undo_possibilities_in_git/
	1.Before staging
	    git stash							temporarily store all changes somewhere else.
	    git checkout -- <file>		   			permanently discard local changes
	    git reset -- hard						Discard all local changes permanently
	2.After staging before commiting
	    git reset HEAD <file>					unstage a file
	    git reset							unstage everything
 	 
       
            
