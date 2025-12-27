class Computer:
    def __init__(self):
        self.__max_price = 5000

    def sell(self):
        print("The computer is sold for {}".format(self.__max_price))

    def set_max_price(self, price):
        self.__max_price = price

c = Computer()
c.sell()

c.__max_price = 10000
c.sell()

c.set_max_price(10000)
c.sell()

#Use _ClassName__privateVarName() to access outside the class.
        