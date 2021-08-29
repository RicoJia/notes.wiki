## Cast
1. ```dynamic_cast``` can be used to check if we get a derived. base -> derived
```cpp
//In an array of ptr
MyChild* = dynamic_cast<MyChild*> (ptr);   //this will succeed if ptr points to a child class object, or it will return **null** if ptr points to a base class object.
if(!ptr){...}       //**use !ptr here, I am not sure what type this is?**  
```

