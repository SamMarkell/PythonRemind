import random
class Number:
    def __init__(self, item):
        self.item = item

    def randomNumber(self):
        while True:
            w = random.randint(1, 1000)
            choice = input(f'Would you like a random number of {self.item}s? (yes/no):  ')
            if choice == 'yes':
                print(f'You now have {w} {self.item}s!!')
                return
            elif choice == 'no':
                print(f'HAVE FUN!!')
                return
            else:
                print(f'INVALID!!')

r = input(f'Give a random item:     ')

i = Number(r)
i.randomNumber()
