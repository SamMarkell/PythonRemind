class Clothing:
    def __init__(self, clothing_type, brand):
        self.clothing_type = clothing_type
        self.brand = brand
    def info(self):
        while True:
            ans = input(f'Would you like info on this piece of clothing? (yes/no):  ')
            if ans == 'yes':
                while True:
                    answer = input(f'What would you like to know? (clothing type/brand/both):  ')
                    if answer == 'clothing type':
                        print(f'Clothing Type: {self.clothing_type}\n')
                        return
                    elif answer == 'brand':
                        print(f'Brand: {self.brand}\n')
                        return
                    elif answer == 'both':
                        print(f'Clothing Type: {self.clothing_type}')
                        print(f'Brand: {self.brand}\n')
                        return
                    else: 
                        print(f'INVALID CHOICE!!')
            elif ans == 'no':
                print(f"I guess you don't want to know.\n")
                return
            else:
                print(f'INVALID CHOICE!!')

ct = input(f'Please provide a clothing type: \n')
br = input(f'Please provide the brand: \n')
ctbr = Clothing(ct, br)
ctbr.info()