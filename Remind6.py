import random
num = random.randint(5, 25)
time1 = random.randint(1, 15)
time2 = random.randint(1, 15)
class Pizza:
    def __init__(self, size, cheese, toppings):
        self.size = size
        self.cheese = cheese
        self.toppings = toppings

    def make_pizza(self):
        print(f'Making a {self.size} with {self.cheese} cheese and with toppings of {self.toppings}')
        print(f'Your pizza will take about {time1 if time1 < time2 else time2} to {time2 if time2 > time1 else time1 } minutes')

    def PizzaFinished(self):
        price = num
        print(f'Your {self.size}, {self.cheese} cheese pizza with {self.toppings} is done!')
        print(f'Price will be ${price}\n')

Pizza1 = Pizza('large', 'mozzarella', 'mushrooms, peppers, and pepperoni')
Pizza1.make_pizza()
Pizza1.PizzaFinished()

Pizza2 = Pizza('large', 'mozzarella', 'pepperoni, sausage, and canadian bacon')
Pizza2.make_pizza()
Pizza2.PizzaFinished()
