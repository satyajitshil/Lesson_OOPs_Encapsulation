class MyClass:
    __private_var = 27
    def __privMeth(self):
        print("I a in class MyClass")
    def hello(self):
        print("Private Variable Value:",MyClass.__private_var)
#Shows output
obj = MyClass()
obj._MyClass__privMeth()
obj.hello()

#Hides output
obj = MyClass()
obj.__privMeth()
obj.hello()

