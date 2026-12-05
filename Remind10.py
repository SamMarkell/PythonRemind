PIN = input(f'Please set a PIN: ')
class Person:
    def __init__(self, name, age, DOB):
        self.name = name
        self.age = age
        self.DOB = DOB
    def getinfo(self):
        while True:
            ans = input('Would you like to access personal info? (yes/no)    ')
            if ans == 'yes':
                while True:
                    access = input(f'Enter your PIN to access personal info: ')
                    if access == PIN:
                        print('Access Granted\n')
                        print(f'Name: {self.name}')
                        print(f'Age: {self.age}')
                        print(f'Date of Birth: {self.DOB}\n')
                        return
                    else:
                        print(f'Access Denied.')
                        print(f'Please Try Again\n')
            elif ans == 'no':
                print('Have a good day.')
                return
            else:
                print(f'INVALID')


person1 = Person('Samuel Markell', 18, 'March 7, 2008')
person1.getinfo()

person2 = Person('Alexander Markell', 22, 'February 19, 2004')
person2.getinfo()