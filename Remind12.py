class College:
    def __init__(self, college, city):
        self.college = college
        self.city = city
    def info(self):
        while True:
            ans = input(f'Would you like to get info on the college? (yes/no):  ')
            if ans == 'yes':
                while True:
                    col = input('What would you like to know? (college/city/both):  ')
                    if col == 'college':
                        print(f'College: {self.college}\n')
                        return
                    elif col == 'city':
                        print(f'City: {self.city}\n')
                        return
                    elif col == 'both':
                        print(f'College: {self.college}')
                        print(f'City: {self.city}\n')
                        return
                    else: 
                        print(f'INVALID\n')
            elif ans == 'no':
                print(f'HAVE FUN!\n')
                return
            else:
                print(f'INVALID\n')

# ISU = College('Idaho State University', 'Pocatello')
# ISU.info()

# CSI = College('College of Southern Idaho', 'Twin Falls')
# CSI.info()

# NNU = College('Northwest Nazarene University', 'Nampa')
# NNU.info()

COL = input(f'Give a college:  ')
CIT = input(f'Give the city that the college is located in:  ')

UNI = College(COL, CIT)
UNI.info()