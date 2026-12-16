class Comculator:
    def __init__(self,a, b):
        self.a = a
        self.b = b
    def add_number(self):
     return self.a + self.b
    def subtract_number(self):
        return self.a - self.b
    def multiply_number(self):
        return self.a * self.b
    def divide_number(self):
        return self.a / self.b

cal1 = Comculator(10,5)
print(cal1.add_number())
print(cal1.subtract_number())
print(cal1.multiply_number())
print(cal1.divide_number())
