Resources: 
1. [Mando](https://www.liaoxuefeng.com/wiki/896043488029600/896954074659008)
## Basic concepts
- HEAD: where am I right now in the repo, or "the last commit in the current branch"
  - detached head means: now HEAD is pointing to a commit, instead of a branch
    - In detached state, you can make experimental changes, without affecting any branches. 
  - [good read](https://www.cloudbees.com/blog/git-detached-head)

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
      - Then go to your branch, check out the <<<<< ==== >>>> marked lines, Edit them?
      - Add and commit
      - git checkout master
      - git merge some_branch --no-ff           #if no --no-ff, there will be no commits for pure addition. 
      - git branch -d devel 
      - git log --one line to simplify the output, see what commits there are
    ```
- Undo undesired changes:		
    ```shell script
  	  # Before staging
  	  git stash							#temporarily store all changes somewhere else.
      or 
      git reset -- hard				    #Discard all local changes permanently
    ```
- if you hit ```git reset accidentally``` try ```git reflog```
- if develop is ahead, how to merge it into my branch? 
		```
		git checkout develop
		git pull	#this only pulls from the same remote branch. 
		git checkout feature
		git merge develop
		```
- Check changes you've made
	```bash
	git checkout develop
	git pull
	git checkout FEATURE
	git diff develop FEATURE
	```
		- sometimes, after git checkout, you may see M, D... Those are uncommited changes from the last branch. You can still see them, but won't after you commit. 
	
- Request for review
	- Make sure your commit is a draft
	- Then, change it back to "ready for review"
	- you can change it back any time: just go under the reviewers - **convert to draft**

- git rebase and squashing
	- Scenario: **once you're going to merge it into develop branch**
	- Workflows
		```git
			gitk or git	log --oneline #to find which commits to squash
			git rebase -i HEAD~2  #this is to pull out the most recent 2 commits, so you can find the last two
			# A file will come up, change the newer commit from "pick" to "squash", close the file
        #the newer one should be close to the bottom
        # This is because a remote repo is more likely to have the older version 
			# Another file comes up, use # to commment out the old commit messages. 
		```

### Other common scenarios
1. remove changes
  ```bash
    git reset HEAD file (unstage staged but uncommited changes)
    git checkout -- file (remove all unstaged changes made to a file)   # -- means to a file, VERY IMPORTANT
  ```
2. delete files
  ```bash
    git checkout --filename   #恢复
    git add filename    #delete filename from stage
  ```

3. clone a branch, or tag
  - **git clone a branch**, ```git clone -b <branch_name> ...```
  - **clone a tag:** 
    - You might find a version in tags. ```git clone -b <tag_name> --single-branch repo```

4. **Create a new branch from an exisiting branch** 
  - ```  git checkout -b NEW_BRANCH branch2?```
  - or 
    ```
      git branch NEW_BRANCH     #so please do git branch -a, not git branch a
      git checkout NEW_BRANCH
    ```
5. rename a branch: 
  ```
  git branch -m <BRANCH_NAME>
  ```

6. **Undo the last changes**
	- ```git reset --hard HEAD~1``` remove the changes since last commit. 
	- ```git reset --soft HEAD~1 (or SHA1)``` -- still keeps the changes. but as unstaged
	- ```git revert``` (TODO) ,adds the unstaged changes as a new commit? (yes, but found some changes were not undone. Need further investigation)
  - **discard local changes** 
    ```
    git stash save --keep-index --include-untracked
    git stash drop
    ```
  - Go back to a previous commit, test. 
      ```
      git checkout COMMIT_SHA1  // don't include ., else you will not enter a "detached state", and anything you do WILL be saved as a last commit
      #do tests
      ```
    - then come back without having any changes, 
      ```
        # don't commit anything
        git checkout BRANCH_NAME
      ```
    - If you want to keep the changes, then make a branch
       ```
          git checkout -b NEW_BRANCH
       ``` 

7. **Start a new account:** 
	- Follow the github page steps closely, add your [personal ssh](https://docs.github.com/en/github/authenticating-to-github/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent)
  -  **reset a url**  
    - ```git remote add NAME URL```
      - E.g, ```git remote add origin git@github.com:ME495-EmbeddedSystems/homework-2-RicoJia.git```
      - Use SSH instead of HTTPs so you always automatically push
8. **delete a branch**
  - ```git push origin --delete BRANCH_NAME``` Delete a branch remotely
  - ```git branch -d BRANCH``` to locally delete branch, if not committed, fails
  - ```git branch -D BRANCH``` to locally delete branch force
9. **list all files**
  - ```git ls-tree -r master --name-only```
10. see config, git config: 
    - ```git config --global user.name "name"``` 
    - ```git config --global user.email "email"```           
11. Copy a commit from one branch to another
  ```cpp
  git cherry-pick COMMIT_SHA
  ```
12. insert a commit before a previous one: 
  ```
    git checkout -b temp PREVIOUS_COMMIT
    git commit 
    git rebase temp develop
    #fix some conflicts
    git add files_changed
    git rebase --continue
  ```
12. Scenario: you want to update your branch from another branch: 
  ```
    git pull origin FEATURE 
  ```
  - if pulling doesn't solve the problem, maybe you're change **is already ahead of the branch!!**
13. Scenario: files exist on another branch, and you want to get them here
  ```
    git checkout FEATURE -- FILENAME
  ```

## Commands 
### Update Repo
- ```git fetch``` + ```git merge``` allows you to choose which branch of local repo you want to update.  
    - conflict: two person changing the same lines.
		- Make sure you remove all the conflict markers ```<<<<<<```, else there will be problems. 
    - ```git fetch```
        - Get update from remote to local branch, including all commits, but this doesn't update anything
    - ```git merge```
        - git mergetool is a good tool to see merge conflicts. 
        - ```git merge``` 
            - will merge try to merge the newest local commit, and the newest remote commit, and you gotta solve merging conflicts. Then, a new commit is created
            - **go to the main branch, then merge feature branch into it** ```$git checkout develop``` ```$ git merge feature```
        ![](git_merge.svg)
        -  Merge two remote branches: 
           ```shell script
              git clone repo.git                         #you can download only one branch?? Well, check git branch -a to see all your options!! 
              git checkout destination_branch            #(could be a remote one, like origin/something, but just type the name after origin)
              git pull --allow_unrelated_histories repo.git branch_name
              commit all changes and push 
            ```
- ```git stash``` Should there be a merging conflict, 
  - git stash: after ```git stash pop```, you might get conflicts
    - to solve it, do ```git add```
  - More comprehensively,
    ```bash
      git stash                                       #save your work aside for working on higher priority tasks. make sure everything is commited or stashed
      git stash list                                  #check out a list of stashes
      git stash apply stash@{0}                       #you can save the changes back to your branch
      git stash pop                                   #to  dump stash here.
      git merge branchB                               #on branch B, merging branch A
     ```
- ```git pull``` pull all branches
    - ```git pull origin BRANCH```
    - git push is equivalent to ```git fetch REMOTE``` + ```git merge```
        - You can also ```git pull --rebase```, which shoves the local commits right after the remote commits. 
        **rebase is good for keeping a linear history** ![](git_pull_rebase.png)
		- But now I prefer 
			```git
				git checkout develop
				git pull 
				git checkout feature
				git rebase develop
				#solve conflict
			```

2. git push 
    - ```git push -u```: -u is to make sure the branch on the remote host will be tracked, so git pull will work seamlessly. 
    - ```git push origin --delete name```, delete remote branch

3. git add: 
  ```
    git add . is dangerous
    git add -p file  # you can incrementally add files 
  ```
    - git has a "buffer" called stage, which is the main difference from SVN. git add is "staging"
    - git commit -am "": a is to add all tracked files to stage.
    - Stage the new file. nothing being added right now but it's telling git that it's going to add something for commit
    - ```git add -A```: **stage all files/deleted files, better than git add.**	

4. ```git commit -m "message"```
    - commit with a message. **BE SURE IT's IN YOUR BRANCH!!**

5. Git Submodules
  - git clone recursive clones the module and all submodules
  - update/download submodules: ```git submodule update --init --recursive```
  - Add git submodules: 
    ```
  [submodule "SUBMODULE_NAME"]
    path = RELATIVE_PATH_TO DESTINATION
    url = destination url
    ```

### Status & Diff
- ```git status```
    - check out files that are added. It will show which 
- ```git diff ```
    - See differences you have made.
        - ```git diff BRANCH1 BRANCH2``` Compare two branches            
    - **git diff of a certain path** ```git diff develop feature PATH```
    - **git diff ignoring white space** ```git diff -w develop feature ```
    - **checking diff between current commit and last commit** ```git diff HEAD^ HEAD```, ^ means one prior commit
    - git diff file: see what's changed

- ```git log``` : show commit history
- ```git show FILE_NAME```: show the file content; ```git show``` just shows **files changed from the previous commits!!**
   
### Branching
- ```git branch -a ```
    - check all existing branches in your repo directory;  
    - \* means current branch; HEAD is the pointer pointing to your current branch
-  ```git branch -d branch_name``` 
    - deletes a local branch
- ```git branch -m rico/Refactored_REST_endpoint```, change name of branch

## Jimmy's Github Rules
1. Create a branch off of develop
  - rico/JIRA_ID_name
  - You can have multiple PRs under the same JIRA Ticket
2. Github User name is First name + Last name
  - CHANGES.txt is generated this way
3. Mark your PR as draft
4. Make sure your tests have been passed! on ```ocean_builds```
5. Add tests if you add a new feature
6. Do not run ```git add .```
  - ```git commit -am ""``` Don't use that, use ```git commit -m```
7. Do not check in temp files. Use ```.gitignore``` for that
8. Post on ocean_pr, even for comments addressed. 
9. Github Best Practices
  - PR should not live > 1 wk. 
  - First work on your own branch. When you're close to finishing it, open a draft PR. 
  - [QA-529] some fixes ... (informative title)
  - post a link to the Channel once code ready for review
  - Delete your branch

## Misc
- How to write .gitignore? 
    - just file names, or *
    - if you want to exclude a file in the current directory: /CMakeLists.txt
    - or a directory: /dist . / means directory, and is relative to where .gitignore resides. 
    
- Continuous Integration and Continuous Delivery
    -  Continuous Integration
        - When you have a conflict, you want to find it quickly, even if they're in the feature branches. 
        - CI will continuously build their versions(?), test the build (the tests are stored in a different locations) (What test?), and and Inform them (?) 

- a bare git repo has only .git, with head, config, etc. 
mirror push to your own repo: 
```git push --mirror https://github.com/<your_github_handle>/lab-exercises.git```
    - Question: can you use ssh instead of https? 
 
- semantic versioning: V 0.1.2 - the first major version, with 1st generation features, and 2 bug fixes 

## References
- [render latex](https://www.codecogs.com/latex/eqneditor.php):
    - Render it, and copy the url from a drop down menu


 	 
       
            
