class MyClass:

    __PrivateVar = "Hello"

    def __PrivateMethod(self):
        print("I am inside class = MyClass")

    def Method(self):
        print ("The value of PrivateVar is",MyClass.__PrivateVar)

a = MyClass()
a.Method()
a.__PrivateMethod()