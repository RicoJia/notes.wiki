========================================================================
## Basics 
========================================================================
1. ways to print: 
    1. ```%``` is ugly: "Hello %s, you're %s" % (first, last)
    3. f-string formatted string
        ```python
        print(f"str: {'on' if true else 'false'}")

        #103 is the number of blanks
        print(f"{1.4567 : 103.2f}") 
        >>>            1.46
        ```
        - nota: no escribe ```f"{arr[""]}"```, "" no se lleva bien con formatted string

2. Scope
    1. Function and local scopes are the same as cpp
    2. If doesn't count as a "new scope", since it's checked only at run time, you can have: 
        ```python
        if True: 
            x=123
        print(x)
        ```
3. For loop 
    - enumeration: to access element and index at the same time
      ```python
      list = ["a","b","c"]
      for index, value in enumerate(list):
        print(index, value)
      ```
    - Inner Mechanism: 
      TODO Read https://web.archive.org/web/20201109034340/http://effbot.org/zone/python-for-statement.htm

    - Must do for step: ```for i in range(start, stop, step)```
        - ```range(start, stop, -1)``` is to go reverse


6. Naming: ```__var``` introduces "name-mangling"
    - externally, ```__var``` will adopt a different name (with _classname at the front), to avoid child class's naming conflicts
        ```python
        class Foo:
            def __init__(self): 
                self.__bar = 23
            def print_bar(self):
                print(self.__bar)
                
        f = Foo()
        f.print_bar()  #fine
        print(f.__bar)  #Error, cuz it's now _Foo_bar_ from dir(f)
        ```
    - ```self._func``` will be ignored by ```import *```, ```self.__func``` will protect from name mangling

7. ```help()``` is a really good function 

9. line profiler https://github.com/pyutils/line_profiler
    - Cprofile, pstats
        ```python
        import cProfile, pstats

        def run_test():
            pr = cProfile.Profile()
            pr.enable()
            BT = BlobTracker(algorithm_config=data["algorithm_config"],
                             zone_geometry=data["zone_geometry"],
                             on_entry=lambda *args, **kw: None,
                             on_exit=lambda *args, **kw: None,
                             get_image_callback=lambda *args, **kw: None,
                             debug=False)
            for (timestamp, heatmap) in data["heatmaps"]:
                BT.update(heatmap, timestamp)
            pr.disable()
            stats = pstats.Stats(pr)
            stats.dump_stats('blob_tracker_test.prof')
        ```
### Philosophy
1. flaws of the python repo: 
    1. so many files with the same name - if you're not familiar, you will be easily confused. do Repo_Module.py

========================================================================
## Math
========================================================================
1. ```divmod(x,y)```

========================================================================
## Keywords and Operators
========================================================================
1. del
    ```python
    # case 1: delete an element from dictionary/list
    result = {}
    del result[topic]  

    #case 2: delete a tuple
    my_tuple = (1,2,3)
    del my_tuple

    #case 3 delete variable
    my_var = 5
    del my_var

    #case 4: delete a user-defined variable
    del my_obj
    ``` 
    - You can't delete items from tuples/strings, cuz they're immutables. 

2. ```return``` keyword: automatically return none

3. ```with``` keyword
  - a context manager has ```__enter``` and ```__exit``` 
  - with will first call ```__enter```, then the code inside, then ```__exit```

4. ```is```: used to identify if two objects are the same object. 
  - ```==``` is to compare their values
  - Cases
    ```python

    True is True  #see True, because True is an object
    None is None  # see True
    
    [] == []      #because list is mutable, == should be used
    {} == {}      #because dict is mutable, == should be used.

    [] is []      # see false
    {} is {}      # see false
    
    '' == ''      
    '' is ''      # string is immutable (once created, value never changes), refers to the same memory location

    () == ()
    () is ()      # tuple is immutable as well
    ```

5. global makes a local variable global
  - Create a global variable inside a function
    ```python
    def func():
      global i = 1
    print i;
    ```
  - Change the value of a global variable
    ```python
    x = 123
    def func():
      global x = 1
    ```

6. ```is``` is to check if the two objects have the **same memory address**, ```==``` is to check deep copies

7. Keyword ```in```: 
    1. test if a contaienr has a value: 
        ```python
        a = [1,2,3]
        3 in a
        ```
    2. Traverse thru a loop: ```for i in ls```

8. ```any``` see if anything in an iterable is true
    ```python
    ls = [1,2,3,4,5,5,4]
    any(num>10 for num in ls)
    ```

9. ```/``` and ```//```
    - ```/``` **always gives floating point**i, ```17/5=3.4```
    - ```//``` gives integer ```17//5=3```

10. ```and``` boolean and. ```&``` bitwise. ```not``` boolean not
    - ```100 == (100 and 150)``` True. 

11. Precedence: **and, or have different precedence!**
    - ```==```
    - ```not```
    - ```and```
    - ```or```
        - ```(1 or 3) is 1```, weird logic, **Don't write it this way!**
    
12. Assignment ```=```
    - **Different from C++**: referenced object don't change if you assign the reference to something else
        ```python
        a = ls
        a = ls2
        ```

        <p align="center">
        <img src="https://i.stack.imgur.com/FdaCu.png" height="200" width="width"/>
        </p>

    - **No easy way to referene part of a list** 
    - Function pass by reference: [link](https://stackoverflow.com/questions/986006/how-do-i-pass-a-variable-by-reference)
        - variables are passed in by reference. 
        - However the outside can see changes only in **mutable variables** 
        - int, str, tuple ... are immutables. list is mutable

  
========================================================================
## Functions
========================================================================
1. args
    - (arg:type) called "type hints", won't be enforced. 
    - Syntax: 
      ```python3
      def headline(text: str, align: bool = True) -> str:   #note, there's a hint for return type as well
      ```
    - style:
      1. space around =
      2. space around ->
      3. no space before :, space after :
    - any number of args using ```*args, **kwargs``` TODO: https://www.geeksforgeeks.org/args-kwargs-python/
    - ```*``` is to make anything associated with it an iterable. So you can iterate over it
    - ```*args``` is basically a tuple of variables, that can correspond to arg.
      ```python
      def func(arg1 ,*args):
          for i in args: 
            print(i)      #see ("haha", "lal"
      func(1, "haha", "lal") 
      ```
    - ```**kwargs``` can be thought of as a dictionary
      ```python
      def func(arg1, **kwargs): 
        for key, value in kwargs.items(): 
          print(key, value)  #see ashwin, lal; sree: lal; 
      func(1,ashwin="lal", sree="lal")
      ```
    - Normalmente ```args.flag``` es false por defecto
2. Style 
    1. ```def func() -> int: ``` this is a function annotation, with return type

3. nested function and ```non-local```
    ```python
    def outer_func(z):
      a = 5
      b = 10
      c = 20
      def inner_func():
        a =100
        print(a)      #see 100, the local a
        print(b)      #see 10, the outer b
        print(z)      # see the value of z
        nonlocal c    #need non-local to access the variabel
        c = 50        # since c is declared nonlocal, you can modify it now
      inner_func()
      print(c)        # see 50
    ```
    - Principles:
        1. inner_func is a nested function, which has access to variables in the outer function.
        2. The outer function variables are by-default read only.
        3. if you declare a variable locally, then that will be a local variable, nothing to do with the outer one
        4. If you declare a variable nonlocal, then you can modify the original copy.
    - nested function can access members
        ```python
        class Foo:
            def __init__(self):
                self.var = 100
            def bar(self):
                def baz():
                    self.var = 999
                baz()

        f = Foo()
        f.bar()
        print(f.var)
        ```

4. closure
  - once a tmp data is passed into an function object, its value gets saved. Three conditions must be met: 
    1. you have a nested function in an outer func
    2. the outer func returns the nested function as an object
    3. the nested func accesses an variable in the outer func.
  - e.g, 
    ```python
    def outer_func(msg): 
      def print_msg(): 
        print(msg)      #nested function can access variable from the outer function. By-default, it's read-only
      return print_msg

    another_func = outer_func("hola")
    del outer_func    # Everything in python is an object, a function object here
    another_func()    # see "hola", which is saved, even tho the original outer_func is deleted
    ```
  - When to use closure: 
    - when you need to save some input data, but just need one function, this is better than class
      ```python
      func1 = outer_func("hola")
      func2 = outer_func("holi")
      ```
  - You can see what's in the closure: 
    ```python
    func1.__closure__   # returns a closure attribute object
    func1.__closure__[0].cell_contents   # see "hola"
    ```
5. decorators: 
    1. a function that takes in a function, do some stuff with it, and return another. That's a "format" to follow, but a basic understanding is it will run the function with a wrapper. 
      - Without decorator, it'd look like this: 
        ```python
        def func(): 
          print("hehe")
        def outer_func(func)
          def inner_func(): 
            print("lol")
            func()
          return inner_func

        another_func = outer_func(func)
        another_func()
        ```
      - with decorator
        ```python
        #Note that the order of functions also changes quite a bit
        def outer_func(func):
            def inner_func(): 
              print("lol")
              func()
            return inner_func

        @outer_func     #this plugs func into outer_func
        def func(): 
            print("hehe")
            
        func()      # you call the same exact function
        ```
      - Python is smart: it can relay the input args for you automatically: 
       ```python
        def outer_func(func):
            def inner_func(a, b): 
              print("lol")
              func(a,b)
            return inner_func

        @outer_func     #this plugs func into outer_func
        def func(msg_a, msg_b): 
            print(msg_a)
            print(msg_b)
            
        func("holi", "hola")      # python will relay the two args to the inner_func
       ``` 
      - decorators heavily use closures and returns a callable
        - **in python, an object with __call__() is a callable**
      - **functions that take in other funcs as arguments are called higher order functions**
        - so map is also a higher-order function
  2. chaining decorators
    ```python 
    def func1(func): 
      def inner(arg): 
        print(func1.__name__)   #this is how you print the name 
        func(arg)
      return inner

    def func2 (func): 
      def inner(arg): 
        print(func2.__name__)
        func(arg)
      return inner

    @func1
    @func2
    def func(msg):      #will first execute func1, then func2. 
      print(msg)
      
    func("holi")
    ```

========================================================================
## OOP 
========================================================================
1. Making private variables with ```_``` prefix (but this not really "private", python doesn't have private members. )
    ```python
    class MyClass: 
        def __init__(self): 
          self._temperature = 123
    ```
    - Also, self._temperature and self.temperature are two different variables. 

2. property 
    - motivation: you need getter and setter functions, but you've had a lot of code that gets and sets a variable directly. ```property``` will make those direct getting and setting go thru the new getter and setter functions
    - e.g, 
        ```python
        class foo: 
            def get_property(self): 
                # just return something
                return 100
            def set_property(self, val): 
                # will be called when setting something
                pass
            temperature = property(get_property, set_property)
            
        f = foo()
        f.temperature = 99
        print(f.temperature)
        ```
    - if you want to use the ```@property```, (**@ is called a decorator**)
        - we can reuse the same function name as the variable, so property can create the property object accordingly
            ```python
            # Making Getters and Setter methods
            class Celsius:
                def __init__(self, temperature=0):
                    self._temperature = temperature

                def to_fahrenheit(self):
                    return (self._temperature * 1.8) + 32

                # getter method
                @property
                def temperature(self):      #note: the name needs to be changed
                    print("getter")
                    return self._temperature

                # setter method
                @temperature.setter
                def temperature(self, value):   # name needs to match the outside variable
                    print("setter")
                    if value < -273.15:
                        raise ValueError("Temperature below -273.15 is not possible.")
                    self._temperature = value

            human = Celsius(37) #in init we're already calling the setter method
            print(human.temperature)    # calling get_temperature
            # print(human.to_fahrenheit())  #calling set_temperature
            human.temperature = -12    #calling set_temperature
            ```
        - **READ ONLY properties (getter only functions) are great for encapsulation**
            ```python
            @property
            def entries(self) -> dict:
                return self._entries
            for bounds in self.entries.values()
            ```

3. You can instantiate a class variable **even after the object's instantiation**, for more flexibility
    ```python
    class foo:
        pass

    f = foo()
    f.temperature = 800
    print(f.temperature)
    ```

4. Static Method
    ```python
    class WindowManager(object):
        def get_start_goal(self, mp):
            WindowManager.show_map(mp, 1)

        @staticmethod
        def show_map(mp: np.ndarray, wait_time=0):
            cv2.imshow(WINDOW_NAME, mp)
            cv2.waitKey(wait_time)
    WindowManager.show_map(some_random_map, 1)
    ```

### Inheritance
1. super is the ctor of childclass
    ```cpp
    class BagWriter01(BagWriter):
        def __init__(self, stream):
            super(BagWriter01, self).__init__(stream)       #ctor of BagWriter
    ```

2. New-style class: in python 3 there're no differences. In python 2, to unify built-in types and user defined types
    ```python
    #new style
    class Obj(object):

    #old style
    class Obj:
    ```

3. Base class function can call child class functions. 
    ```python
    # Parent class calls function in derived class
    class A:
        def foo(self):
            self.bar()

        def bar(self):
            print("from A")

    class B(A):
        def foo(self):
            super().foo()

        def bar(self):
            print("from B")

    B().foo()   #calls "from B"
    ```

### Misc 
1. Helper functions: 
  - isinstance: checks if an object is an instance of class/type 
    ```python 
    isinstance(some_list, list) #checks if this is a list
    ```

2. see a class internal functions using ```dir```: 
  ```python
  class Bday: 
    pass    #pass works in class too
  bday = Bday()
  print(dir(bday))    # this will print __class__, __init__....
  #if Bday is an iterable, you will see __iter__ and __next__
  ```

========================================================================
## Resource Management
========================================================================
1. context manager:
    1. motivation: we want to open a file and close the file automatically. File is a resource, you can't open so many files at the same time.
        - can be used for opening/closing a connection as well.
    2. contextmanager can manage that:
        ```python
        class ContextManager():
          def __init__(self):
            #initialize the context manager
          def __enter__(self):
            #open a file
          def __exit__(self):
            #exit a file

        with ContextManager as manager:   #this will create context manager, then trigger __enter__()
          # stuff AFTER __enter__()
        ```
    3. use contextmanager decorator so any function following the following pattern will act as a context manager:
        ```python
        from contextlib import contextmanager
        @contextmanager
        def some_func():
          #stuff you'd put into __enter__
          yield     #this is like a separator
          #stuff you'd put into __exit__
        with some_func() as manager:
          #stuff
        ```
        - seems like you can return another object from yield:
          ```python
          def some_func():
            #...
            yield SOME_OBJ
            #...
          with some_func() as manager:  will get SOME_OBJ
          ```

========================================================================
## Data Types 
========================================================================
### Basic Types
1. msg_buf = b''  this is bytes.
    - ```'A' != b'A'```, cuz in Python3, byte is not the same as char. ```b''``` is byte array, used to present low level stuff.
    - number to bytes: ```(1024).to_bytes(number_of_bytes, BYTEORDER)```. Byte order can be little endian or big endian.
    - Concatenate raw bytes: 
        ```
        raw_bytes = b''
        raw_bytes += (1024).to_bytes(num_of_bytes, BYTEORDER)
        ```
    - ```0xff``` is the same as ```0xFF``` in Python
2. the ptr of the same object may change
    - id: each python object has an id. When a variable is assigned a new value, it becomes a different object.
      ```python
      >>> x = 888
      >>> hex(id(x))
      '0x107550050'
      >>> x = 888
      >>> hex(id(x))
      '0x10736aef0'
      ```
    - exception: small ints, in [0, 50] are singletons, so their ids won't change. None is a singleton too.
    - python tries to abstract away pointer as it's against the zen of python. Also Python focuses on usability of speed.
    - modules in Python is singletons

3. [time complexity](https://wiki.python.org/moin/TimeComplexity). list find, pop are o(n). set is o(1) 

### Iterator
1. "Iterable": something you can iterate over, like a list, dictionary. **You can get an iterator from it**
  - Use next() on iterables
  - Use ```iter()``` to get an iterator
  - Use ```for i in ``` to loop over 
  1. Minimal Iterable Example
    ```python
    class Bday:
        def __iter__(self):
            return self
        def __next__(self):
            return 100
            # raise StopIteration   #or do this

    bday = Bday()         # __iter__ returns an iterator
    print(next(bday))     # __next__ returns the next value of the iterable
    ```
    - you must have ```__iter__``` and ```__next__``` for iterators
  2. iterables are everywhere, like list, tuple, etc.
    - but iterable itself cannot do next().
    - You have to get an iterator
    - Then you can do next()
      ```python
      ls = [1,2,3]
      ls_iter = iter(ls)
      next(ls_iter)
      ```
    - or ```for i in```
      ```python
      for i in ls_iter:
        print(i)
      ```
    - dictionary
      ```python
      #create an iterable from dictionary
      dict =  {"one": 1, "two":2}
      dict_iterable = dict.keys()
      dict_iterator = iter(dict_iterable)
      print(next(dict_iterator))

      for i in dict_iterable: 
        print(i)    #print each key, but sequence is not guranteed
      ```

2. Design Pattern: read all elements in iterable, then quit
    ```python
    def Bday_Gen(): 
        yield 1
        yield 2
        yield 3
    bday_gen = Bday_Gen()
    while (True): 
        try: 
            print(next(bday_gen))
        except StopIteration: 
            break
    print("Done")
    ```

### Generator
1. Generator: iterable that can be iterated only once. 
    - Do not store all values in memory at once, generated on the fly
    - **Can be iterated only once**

2. Generator using yield, Example - Make an iterable could be lengthy
    - use yield, which is like return, but returns a generator object
        - This generator object does not run the code, until ```for i in``` is called. 
        - **Good for stuff that's generated indefinitely, real time**
        - terminates the loop comes to an end. 
    ```python
    def Bday_Gen(): 
        yield 1
        yield 2
    bday_gen = Bday_Gen()
    print(next(bday_gen))
    print(next(bday_gen))
    print(next(bday_gen))   # you get a StopIteration exception
    ```
3.  ```for ... in``` is a generator object
    ```python
    g = (x for x in range(10))
    # print(next(g))   # this is totes valid
    for i in generator: 
        print(i)
    for i in generator:     # Illegal since it can be iterated only once
    ```

### Functions that supports iterables
1. list.extend() adds an iterable's values to the list
    ```python
    list_1 = [1,2,3]
    list_2 = [4,5,6]
    list_1.extend(list_2)   # list_2 is an iterable,
    list_1.extend(create_generator())   #generator is also an iterable
    ```
    - better than +=, because ```extend loads local, closure, and global variables```, but ```+=``` loads only legit local variables
        ```python
        def main(): 
          l = [1,2,3]
          def foo(): 
            l.extend([4])
          def bar(): 
            l += [4]
        foo()
        bar() # will fail
        ```

2. higher order functions: 
    - map: apply a transform to the old iterable, and store in a new iterable
    - filter
        - apply predict to the old iterable, and store the "true" ones into a new iterable
            ```python
            filter(function, sequence)
            ```

### Dictionary 
1. Creation: dict is slower than literal syntax
    - dict 
      ```python
      dict(name = "john", age = 13)
      ```
    - ```**dict``` will expand dictionaries keys and values. **But they keys must be strings**
        ```python
        dict = {1:2, 3:4}
        dict_2 = {"1":2, "3":4}
        def func(x,y):
          pass
        func(**dict)    #not working cuz keys are not string
        func(**dict2)

        dict(**dict_2)    #create a dict
        ```
    - literal syntax: 
      ```python
      {"name": "john", "age":13}
      ```
    - Build this dict: 
      ```python
      {track_id: track for track_id, track in self.track_status.items() if track["status"] == "active"}
      ```
    - Merge two dicts: ```{**dict1, **dict2}```


2. Access
    - safeway to check if key is in dictionary: (don't use dict.get() though) 
        ```python
        if key in dict.keys()
        # if dict.get(key): will raise: The truth value of an array with more than one element is ambiguous.
        ```
    - first element in dictionary: ```next(iter(dict))```, need ```iter``` because dict is not an iterable

3. Sort dictionary by value (ascending order) 
    ```python
    dic = {1:100, 2:3}
    #return a list of, cuz dic.items() returns that list
    sorted(dic.items(), key=lambda x:x[1])
    sorted(dic.items(), reverse=True, key=lambda x:x[1]) #descending 
    ```

4. Deletion: during looping, we can't delete a pair directly, but we can do this: 
    ```python
    for i in tuple(dict.keys()): 
      del dict[i]
    ```
    
### String
1. str::split
    - to split a string into a list of words, based on delim
        ```python
        str_ = "lol, lol"
        print(str_.split(','))    # see['lol', ' lol']
        ```
2. Read pickled string: 
    ```python
    input_dict = pickle.loads(payload)
    ```
3. ```str.endswith("s")```
    - ```str.center(5, "*")```, in total len(str) is 5, with * on the sides

### List 
1. create a list
    1. By reference ```ls1 = ls2```
    2. Copy (**must require .copy()**) 
       ```python3
       ls1 = ls2.copy()
       ls1 = list(ls2)
       ``` 
    3. With n elements: ```ls = ["ls1"]*10```
        - ```[None] * 3``` gives ```[None, None, None]``` 
        - But in other cases (mutables), you're creating lists of **references to lists**: ```ls = [[]] * 2``` has 2 refs to the same list. So if you do ```ls[0].append(1)```, you will see ```ls - [[1], [2]]```. 
            - To avoid, ```ls = [[] for _ in range(2)]```
    4. List Comprehension (lists made up of many loops)
        ```python
        ls = [num for num in ls if len(num) > 5]
       
        ls = [1,2,3]
        ls2 = [4,5,6,7]
        [(i,j) for i in ls for j in ls2]  #(1,4), (1,5), (1,6), (1,7)...
        ```
        - if else in place: ```ls = [i+1 if i < 5 else i-1 for i in range(10)]```
        - But **No way to make if elif, else in one line**

2. Loop through multiple lists at the same time
    ```python
    ls = [1,2,3]
    ls2 = [4,5,6,7]
    for i, j in zip(ls1, ls2): 
      print (i,j)   #you'll see 1,4; 2,5; 3,6; 
    ```

3. Indexing ```list[:2][::-1]```
    - search for index ```list.index("CONTENT")```
    - ```ls[::-1]```

4. Operations: 
    - add items: ```list.append()```
        - **Don't do list.append(another_list), do list+=another_list**
        - insert at the beginning: ```ls.insert(INDEX, item)```
        - Differences bw ```append```, ```+=```: ```list.append(number)```, ```list+=another_list```
    - Remove Items 
        - ```list.clear()```
        - ```list.remove("content")```
        - ```list.pop(INDEX)```
    - Duplicates
        ```python
        ls = [1,2,3]
        [ls] * 3    # ([[1,2,3], [1,2,3], [1,2,3]]), but are references to the same mutable. (so int is fine)
        [ls for i in range(3)]  # these are separate ls.
        (1,) * 3        # same thing for tuple
        ```
### Tuple
1. tuples are faster and smaller than list
    ```python
    def foo(): 
        return 1,2
    l = foo()   #1,2
    ``` 

2. **Quirk about tuple**: when constructing tuples of a **SINGLE** element, we have to append ,. In other cases (e.g, no elements), no need. 
    ```python
    tuple = (1) #error
    tuple = (1, )
    ```

3. partial for binding: 
    - How it works: (apart from kwargs support)
        ```python
        def partial(func, *part_args):
            def wrapper(*extra_args):
                args = list(part_args)
                args.extend(extra_args)
                return func(*args)
            return wrapper
        func_wrapper = partial(func, 1)
        func_wrapper(12)        # pass 12 in as extra_args
        ```
    - kwargs
        ```python3
        from functools import partial
        def func(a, b): 
            print(a, b)
        func_w = partial(func, b = 12)
        func_w(a = 13)
        ```
========================================================================
## Multithreading
========================================================================
1. you actually just have one thread
    ```python
    # foo_thread = threading.Thread(target=start_foo, args=())
    # foo_thread.start()
    foo_thread.join()
    ```
    - **Python multithreading is still better than single-threaded**, because for optimizable functions such as sleep(), you can wait while executing another one!!

2. Many data structures in Python is atomic, because of the single-threaded model. As long as there's only one store/read from the variable in the **bytecode**
    ```python
    import dis 
    def foo(): 
      a+=1
    dis.dis(foo)
    # see this: 
      0 LOAD_GLOBAL              0 (true)
      2 STORE_FAST               0 (a)
      4 LOAD_CONST               0 (None)
      6 RETURN_VALUE
    ```

3. concurrent.features
    - ```ThreadPoolExecutor``` and ```ProcessPoolExecutor``` (launch some processes)
    - still needs ```GIL```
    - example: 
        ```python
        from concurrent.futures import ThreadPoolExecutor
        from time import sleep

        def return_after_5_secs():
            sleep(2)
            return "holi"

        pool = ThreadPoolExecutor(3)
        fut = pool.submit(return_after_5_secs)
        print(fut.done())       # see false
        print(fut.result())     # returning "holi"
        ```

4. RLock- reentrant lock, or recursive lock. Can be locked by the same thread without block, but also need to be unlocked by the same thread. 
    ```python
    import threading 
    lk = RLock()
    with lk: 
    ```

5. ```thread.event()```: like conditional variable. It has a flag inside, and wait, until another thread calls ```event.set()```
    ```python
    import threading
    import time
    def foo(ev):
        print(f"flag: {ev.isSet()}")
        ev.wait(20) #timeout
        print(f"flag: {ev.isSet()}")
    ev = threading.Event()
    th1 = threading.Thread(name="Th1", target=foo, args=(ev,))
    th1.start()
    time.sleep(3)
    ev.set()  # set event flag to true, then ev will stop waiting
    #reset the event flag to false
    ev.clear()
    ```

6. Pool - create sub-processes: 
    - what does ```pool.map()``` return? why do we need ```*```?
    - ```Nestable Pool```: nondaemonic pool?

7. ```threadpool executor``` 

### Lessons Learned
1. If a thread has no response, maybe it's dead. 
    - if a thread appears with no response, then the thread is dead. 
========================================================================
## Data Structures
========================================================================
1. JoinableQueue vs Queue
    ```
    put(block=true): will block until a free slot is available. Else, an ``` queue.Full``` will be raised. 
    ```
    - ```queue.queue``` is a threadsafe data structure

2. ```deque```
    ```python
    from collections import deque
    q = deque (maxlen = 3)
    q.append('a')
    q.append('b')
    q.append('c')
    q.append('d')
    print(q)    # see b c d
    print(q.popleft())  #b
    ```
========================================================================
## Low level 
========================================================================
### Logging and Warning
1. Warnning
  ```python
  raise StopIteration
  raise ValueError("Temperature below -273.15 is not possible.")
  ```

### OS
1. signals: 
    - SIGUSR
        ```python
        os.killpg(os.getppid(), signal.SIGUSR2)
        ```

2. print in sighandler
    - due to its implementation, print is not thread-safe. [issue](https://bugs.python.org/issue24283), Work around: 
        ```python
        def thread_print(str_msg):
        t = threading.Thread(target=print, args=(str_msg,), kwargs={"flush": True})
        t.start()
        t.join()
        ```

### Import
1. relative import
    ```
    └── project
        ├── package1
        │   ├── module1.py
        │   └── module2.py
        └── package2
            ├── __init__.py
            ├── module3.py
            ├── module4.py
            └── subpackage1
                └── module5.py
    ```

2. If we have the above class and func definitions:
    ```
    package1/module2.py contains a function, function1.
    package2/__init__.py contains a class, class1.
    package2/subpackage1/module5.py contains a function, function2.
    ```
    1. import function1 into the package1/module1.py
      ```from .module2 import function1```
    2. import class1 and function2 into the package2/module3.py
      ``` python
      from . import class1 #. means the current package, and __init__ is automatically imported as a module
      from .subpackage1.module5 import function2
      ```
    3. import function 1 into module5.py
      ```python
      from ...package1.module2 import function1     # .. ... can be used as well.
      ```

3. Cautions:
    1. No . .. ... in import
    2. if launched as a single file, "__name__" becomes "__main__", so it doesn't contain package structure info
        - Python doesn't look at the file system structure, so **you cannot do from .. import**
        - If a file is launched by another file, then "__name__" will become the relative file path.
        - **Why do we need if__name__ == __main__**: cuz otherwise if it's imported, the program will start. 

### OS
1. list all files
    - iterative 
        ```python
        for root, subdir, files in os.walk(input_dir): #subdir is a list of sub dirs under the current dir
            for item in files: 
                input_file = str(os.path.join(root, item))
                print(input_file)
        ```
    - ```os.listdir(path)```: list all immediate files in the path

2. Command line argument
    ```python
    import sys
    print(sys.argv[1])   #will see -t, or something like that, be careful with -
    ```

3. [simulate key strokes](https://nitratine.net/blog/post/simulate-keypresses-in-python/)

4. remove a file: 
    ```python
    import os
    os.remove(file)
    ```
5. Get file path
    ```python3
    path = os.path.dirname(os.path.abspath(__file__)) + "/test.png"
    ```
    - basename
        ```python
        import os
        os.path.exists("path")
        os.path.basename("/home/jj")  #basename is jj
        ```
6. remove a file: ```os.remove(pickled_bag)```

7. print to stderr: ```sys.stderr.write("something")```

9. glob - find files with wild card: 
    ```python
    for name in glob.glob("/path/*md")
    ```

### time
1. time.time(), float, seconds, since epoch
2. ```time.strftime("%Y, %m, %d")```  #returns string that corresponds to the formatted string 
3. ```perf_counter()```: tick is much faster than time()
    

### Serial 
1. example 
    ```python
    import serial 
    ser = serial.Serial("/dev/ttyUSB2", 9600, timeout=2)
    byte = (0xFF).to_bytes(1, "little")
    ser.write(byte)
    while True: 
      a = ser.read(1)
      if a: 
        print(ord(a))
    ```
    
========================================================================
## Applications
========================================================================
1. argparse
    ```python
    import argparse
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)  #THIS IS GREAT!
    group.add_argument("--path", type=str, help="path to directory with labeled tracker bag files in it")
    parser.add_argument("--subdirectories", required=False, action="store_true", help="include subdirectories when searching a path")
    args = parser.parse_args()
    if args.path is not None: 
      with open("path", 'r') as input_file: 
        config = yaml.safe_load(input_file)
    ```
2. How to test the vaVlidity of YAML?
    ```python
    import yaml
    with open(input_file, 'r') as file: #file handler
      data = yaml.safe_load(file)
    with open(output_file, 'w') as file:  #without w will see "object not writable error"
      yaml.dump(data, output_file)
    ```
    - yaml.dump: the same key-value order 

3. catching the python exception, add it with something else.
    ```python
    # Method 1
    try:
      do_Stuff()
    except:
      #do something else

    #Method 2
    try:
      do_Stuff()
    except BaseException as error:
      print(error)
    ```
    - Exception before Python 3.11 is kinda expensive if no exception is raised.

4. colored text
    ```python
    from termcolor import colored
    print(colored('hello', 'red'))
    ```

========================================================================
## Testing
========================================================================
1. mock
  - patch
    - to substitute an object or function in a test (so you don't have to actually call something, like an RTSP call)
    - Set up:
      ```python
      # src.py
      import unittest.mock    #python3
      from some_module import some_func
      def func()
        return some_func()

      # test_src.py
      # mock.patch("src.some_func")     #IMPORTANT: should be where it's used, not where it'd defined.
      # mock.patch("src.some_func", return='some_value')    # return the value
      ```
      - side_effect
        ```python
        # mock.patch("src.some_func", side_effect=ITERABLE)    # return the next value of the iterable
        # mock.patch("src.some_func", side_effect=SOME_EXCEPTION)    # raise the exception every time
        # mock.patch("src.some_func", side_effect=SOME_VALUE)    # return the value every time
        ```
      - import sequence: import function to be patched -> import patcher function, then make a patch -> start the patch -> import the big process you want to run.
    - mock test
      1. decorator method
        ```python
        from src import func
        #mock.patch('src.some_func', return_value = b'lol')
        def test_func(mock_check_input):   #mock_check_input as a dummy input, required by mock
          actual_res = func()   #Now mock is acting as some_func in func
          assertIn(actual_res, "actual_result")
        ```
      2. context manager TODO
      3. inline
        ```python
        class TestExamples(TestCase):
          def setUp(self):    #in Python Unit Test, setUp is called first
            self.patcher = mock.patch('src.some_func', return_value = b'lol')
            self.patcher.start()

          def test_func(self):
            actual_res = func()   #Now mock is acting as some_func in func
            assertIn(actual_res, "actual_result")

          def tearDown(self): #tearDown is called last
            self.patcher.stop()
        ```
2. Pytest
    1. Pytest by default. **Not recommend pytest ... -s, since it may run with python2**
      - runs files that start with ```test_``` 
      - or end in ```_test```. Test method will start with ```test```, not necessarily ```test_``` 
      - run pytest: 
          1. ```py.test``` will run all tests in the current directory
          2. ```py.test test_blah.py``` 
          3. ```python3 -m module_name```, ```module_name``` is on the python module path
            - ```python3 -m pytest test_blah.py```
    2. pytest fixture
        - code run before running every single test. Return value will be stored as input
        - marked as fixture: ```@pytest.fixture```
        - e.g,
          ```python
            import pytest
            class Fruit:
                def __init__(self, name):
                    self.name = name
                def __eq__(self, other):
                    return self.name == other.name

            @pytest.fixture
            def my_fruit():
                return Fruit("apple")
            @pytest.fixture
            def fruit_basket(my_fruit):
                return [Fruit("banana"), my_fruit]

            def test_my_fruit_in_basket(my_fruit, fruit_basket):
                assert my_fruit in fruit_basket
          ```
    3. Good practice: 
      - try to use assert() for exit

    4. pytest: to enable printing: ```pytest myfile -s```

    5. Will just Skip, reason not printed here. 
        ```python
        @pytest.mark.skip(reason="Looks like encoding.py and video.py have been deprecated. Need to confirm with Santi")
        def test_extract_keyframes():
        ```
========================================================================
## Tools 
========================================================================
### Ipython
- breakpoint: ```b file:line```


========================================================================
## Lessons Learned 
========================================================================
## Bad Design of Python - Reduced Visibility!
1. ```stage.bags_port.connect_to(bags)``` - names are not consistent
2. conditions can be combined:
    ```python
    // example 1 - uploading.py
    if feed_id in self.__config.witness_feeds:
        self.__executor.submit(self.__upload, bag_unit)
    elif not safe_to_discard:
        self.__executor.submit(self.__upload, bag_unit)

    // example 2 -uploading.py
    logging.basicConfig(level=logging.DEBUG)        # need logging level to be above debug
    if len(self.__relevance_score_history) < self.__relevance_score_history.maxlen:
        logging.debug("can't discard bag since relevance history is not full")
        return False
    has_any_relevance = any(self.__relevance_score_history)
    if has_any_relevance:
        logging.debug("can't discard bag, there's relevance in history")
        return False
      ```

## Good THINGS_YOU_WANT_TO_WRITE
1. If you feel like there're a lot of params, then put them in a kwargs


========================================================================
## Common Code 
========================================================================
1. Math 
    ```python
    sys.maxsize: 2**31 - 1 or 2** 63 -1
    ```

2. Basic Loop and for
    ```python
    if 10000 <= number <= 30000:
        for j, c in ((0, dx >= 0), (1, dx < 0)):
            print(j, " ", c)
        =>
        j = 0, c = False
        j = 1, c = True
        ...
    ```

3. heapq
    ```python
    import heapq
    li = [5, 7, 9, 1, 3]
    heapq.heapify(li)
    heapq.heappush(li,4)
    print (heapq.heappop(li))
    ```
    - Error: truth value of array with more than one element error. [link](https://stackoverflow.com/questions/39504333/python-heapq-heappush-the-truth-value-of-an-array-with-more-than-one-element-is)
pushing to the same heap, will see.
        ```python
        heapq.heappush(heap, (-60, np.array([1,2])))
        heapq.heappush(heap, (-60, np.array([1,2])))

        # sln: 
        # also Python has a counter
        from itertools import count
        tiebreaker = count()
        heapq.heappush(heap, (-60, next(count), np.array([1,2]))
        ```


5. Dictionary
    ```python
    # using np array as a key in dictionary, have to use to_bytes
    my_dict[my_array.tobytes()] = None
    arr = np.frombuffer(k, dtype=)

    # if no value is found, get() will return default value (like None), dict[key]will raise an error
    person = {}
    person.get("key")   #get None
    person.get("key", "hehe")   #get hehe, default value
    person["key"]   # get KeyError
    ```

7. List 
    ```python
    # None in list
    ls = [1, None]
    if None in ls:
        print("lol")

    #sort
    ls = [(1,2), (2,-90), (3, 90)]
    sorted(ls)  # see [(1, 2), (2, -90), (3, 90)], always compares the first element!
    ```

8. Functions 
    ```python
    lambda input: output
    self.find_new_parent_dist(self, new_pt, k)  # stupid mistake for having self in it

    #kwargs
    def test_kwargs(**kwargs):
        print(kwargs)   # should see a dictionary
        print(kwargs["foo"])
    test_kwargs(foo="bar")
    ```

4. class 
    ```python
    print(obj.__class__.__name__)
    ```

9. OS 
    ```python
    os.path.join("/path_a", "dir_without_/")
    os.chdir(persistence_folder)    #change directory to that file.
    # check if dir exists, remove (remove dir has to use shutil.rmtree())
    os.path.isdir("")
    import os
    if not os.path.exists('my_folder'):
        os.remove(file_path)
        os.makedirs('my_folder')
        os.rmdir(dir_path)  # empty dir
        shutil.rmtree(folder)   #folder and content

    #write to file
    with open("file.txt", 'w') as file:   #open is a context manager
       file.write("Hello World")
    ```

10. zipfile, see [examples](https://github.com/RicoJia/notes/blob/master/examples/python_examples/file_related.py)
