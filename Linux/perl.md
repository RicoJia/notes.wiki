## Basics
1. Why perl: 
    - text manipulation. 
    - High level script language, can be embedded in web servers.
    - [online Perl IDE](https://ide.geeksforgeeks.org/VQWhtqE5V9), or just ```perl something.pl```
    - ls | perl -e 'while(<>){print("$_ lol\n");}'

2. one-liner 
    ```python
    # while(<>) will automatically pop all args, and the variable is stored in $_
    ls | perl -e 'while(<>){print("$_ lol\n");}'
    ```
