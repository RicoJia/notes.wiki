def func2():
    """TODO: Docstring for func2.
    :returns: TODO

    """
    raise RuntimeError("ERROR")

def func1(): 
    try:
        func2()
    except: 
        print("1")

func1()
