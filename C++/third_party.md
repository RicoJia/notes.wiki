## Pybind 
### Build 
- you need ```sudo apt-get install libpython2.7-dev python-numpy``` to install python properly
- lib.so is what you need
- key elements
  ```cpp
  #include <pybind11/pybind11.h>

  namespace py = pybind11;

  PYBIND11_MODULE(example, m) {
      // optional module docstring
      m.doc() = "pybind11 example plugin";

      // define add function, name
      m.def("add_py", &add, "A function which adds two numbers");

      // bindings to Pet class
      py::class_<Pet>(m, "Pet")
          .def(py::init<const std::string &, int>())    //this is the initializer
          .def("go_for_a_walk", &Pet::go_for_a_walk)
          .def("get_hunger", &Pet::get_hunger)
          .def("get_name", &Pet::get_name);
  }
  ```
  - in a test, check if something exists
    ```
    assert 'codec' in packet
    assert 'buf' in packet
    ```
### Data type 
- py::str to regular string: obj.cast<std::string>();
- tuple
  ```cpp
  py::tuple args = py::make_tuple(1234, "hello", some_instance);
  ```
- py::dict:
  ```python
  dict.get(key) = dict[key]
  dict.get(non_existent_key, val)   #return val
  ```
  - operations
    1. iterate
      ```cpp
      void print_dict(py::dict dict) {
          /* Easily interact with Python types */
          for (auto item : dict)
              std::cout << "key=" << std::string(py::str(item.first)) << ", "
                        << "value=" << std::string(py::str(item.second)) << std::endl;
      }
      ```
    2. read directly
      ```cpp
      bool yes = dict["yes"].cast<bool>()
      ```
  - Pybind quirk: copy construction is never real "copy construction" - **always pushes a reference to it**
    ```cpp
    dict["lol"] = another_dict
    another_dict["foo"]  = "dummy"  #make some modifications
    dict["bar"] = another_dict      #you will see the last modifications only, because copy construction is actually reference.
    ```
- operations
  1. you need to cast everything, once getting an object from a dictionary
    ```python
      py::array_t<uint8_t> input = arcomm_msg["raw_data"].cast<py::array_t<uint8_t>>();
    ```
  2. common way for copying from py::array_t to a structure:
    1. get size of the array:
    ```
      py::array_t<uint32_t> arr;
      uint32_t size = arr.shape(0) * arr.ndim();
      Foo* f = new Foo();
      memcpy(f, arr.data(), size);
    ```

### Functions
- callback:
  ```cpp
    //Python
    def cb (dict):
        print(dict)
    foo.registerCallback(batch_reporter_callback)

    // cpp
    using Callback = std::function<void(py::dict)>;
    void registerCallback(Callback cb){
      cb_ = cb;
    }
    PYBIND11_MODULE(Foo, m)
    {
      py::class_<Foo>(m, "Foo")
        .def("registerCallback", &Foo::registerCallback, "doc");
    };
    // call the python callback
    // release gil_scoped_lock held by python so we can call the callback, then let python reacquire it
    py::gil_scoped_release release;
    cb_(dict);
    py::gil_scoped_acquire acquire;
  ```
- Do we need custom deleter for del in python?  - No.
### Multi-threading
- Python just is just like a single-core processor doing context switching.
- GIL is held by ```Python thread```when you go to C++ python and comes back to Python,
  1. do ```py::gil_scoped_release release;``` to release the lock into cpp space
     - check source code, this is **RAII**, so it's valid only for that space
  2. execute the C++ function
- check GIL held status
  ```python
  auto report_gil_status = []() {
      auto is_gil_held = false;
      if (auto tstate = py::detail::get_thread_state_unchecked())
          is_gil_held = (tstate == PyGILState_GetThisThreadState());

      return is_gil_held ? "GIL held" : "GIL released";
  };
  std::cout<<__FUNCTION__<<"gil held: "<<report_gil_status()<<std::endl;
  ```
- You need to use gil for creating ```py::dict```
  ```cpp
    py::gil_scoped_acquire acquire; 
    py::dict di; 
    di["he"] = 1; 
    py::gil_scoped_release release; 
  ```


### Quirks
    - how to pass an argument by reference? no workaround (as some inputs are immutable in python)
    - How to generate a reference and use it properly?
      - for string, a new py::string (so it's a copy) is created, 
      - for STL containers, you should ```make_opaque``` before passing the reference.

