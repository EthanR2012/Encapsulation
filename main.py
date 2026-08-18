class Computer:
    def __init__(self):
        self.max_price = 900
    def sell(self):
        print("Selling Price: {}".format(self.max_price))
    def setMaxPrice(self, price):
        self.max_price = price

c = Computer()
c.sell()

# change the price
c.__maxprice = 1000
c.sell()

# using setter function
c.setMaxPrice(1000)
c.sell()