### sample workflow

2.  Feature Branch
    1. you have 
        - master branch (the final product, everytime you push here, users will receive notification)
        - release branch (testing features)
            - If you have a bug fix of a previous commit, you can start from that old commit. Then, merge this branch with features under-development
        - devel branch (pushing untested, bug-free features)
            - semantic versioning: V 0.1.2 - the first major version, with 1st generation features, and 2 bug fixes 
        - feature branch (each feature has a branch)
            ```$git checkout -b branchname```
            **```$ git push origin branchname```**
            -  Most of these feature branches are deleted after the review. 
    2. Use pull request to move up.
        - Make sure the base of the pull request is `develop`, compare is your branch
        - Write the branch name in the request
        - Squashing pull request: it's an option to collapse all commits in your pull request into one. 
        
    ![](git_feature_branches.png)
### Concepts
- Conflicts: changes made to the same file, by different ppl. Bw head and >>>>, there's local changes. Bw >>> and tail, there's remote changes
![](./git_conflict.png)
- git fork: create a copy of the public repo on your own Github. This allows you to contribute to the repo
- git log --oneline: this gives you precise log history 


### knowledge
1. bare github repo:        // why do you do bare repo? 
only with .git, with head, config, etc. 
mirror push to your own repo: 
```git push --mirror https://github.com/<your_github_handle>/lab-exercises.git```
    - Question: can you use ssh instead of https? 

2. git push 
    - ```git push -u```: -u is to make sure the branch on the remote host will be tracked, so git pull will work seamlessly. 
    - ```git push origin --delete name```, delete remote branch
                 

3. Create a new branch from an exisiting branch 
$git checkout -b branch1 branch2?

4. git reset --hard HEAD^
remove the last commit. 

5. git remote
    - setting url from https to ssh: ```git remote set-url origin https://hostname/USERNAME/REPOSITORY.git```
    - see current remote repo: git remote -v

6. git clone
    - clone a branch: git clone -b <branch_name> ...

7. clone a tag: You might find a version in tags. 
git clone -b <tag_name> --single-branch repo

