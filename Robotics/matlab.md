========================================================================
## Basics
========================================================================
1. How to run program: step, or run

2. ```ginput()``` gives you a set of points from screen

3. matrix 
    - ```a = [1, 2, 3; 4, 5, 6]```
    - ```mat(1,1)```: how you access it, starting from 1
    - appending a new element: ```arr(1) = 3```
    - last element: ```arr(some_index)```
    - ```[mat1; mat2; mat3]``` is how we stack them
    
4. ```polyval``` evaluate a polynomial (Pnxn<sup>n<\sup> + ...) decending powers ```polyval([], num)``` 
    ```matlab
    flipud(list): reverse it
    ```

5. function definitions are **behind** the script

6. ```help zeros```: help

7. indentation in matlab doesn't matter

8. ```clc``` clean screen

9.  ```;``` suppress command line inputs

10. nested func: all variables are the same here
    ```matlab
    function foo()
      x = 100; 
      function bar()
        x = 99;
      end
    end
    ```

11. function return, must be like ```function [var] = something()```

12. if -else -elif
    ```matlab
    if 
    else 
    elseif 
    end
    ```

13. ```nargin```: number of arguments

## Los que faltan en MATLAB
1. matlab no tiene ```+=```
2. Definir variables globales es difficil, atraves de los archivos 
3. ```arr(1:2) = [1;2]``` es valido 
