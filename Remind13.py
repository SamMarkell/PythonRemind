class City:
    def __init__(self, city, state,  created_year):
        self.city = city
        self.state = state
        self.created_year = created_year
    def info(self):
        while True:
            ans = input(f'Would you like info about a city? (yes/no):  ')
            if ans == 'yes':
                while True:
                    MyAns = input(f'What would you like to know about the city? (city/state/the year founded/all):  ')
                    if MyAns == 'city':
                        print(f'City: {self.city}\n')
                        return
                    elif MyAns == 'state':
                        print(f'State: {self.state}')
                        return
                    elif MyAns == 'the year founded':
                        print(f'Founded: {self.created_year}\n')
                        return
                    elif MyAns == 'all':
                        print(f'City: {self.city}')
                        print(f'State: {self.state}')
                        print(f'Founded: {self.created_year}')
                        return
                    else:
                        print(f'INVALID ANSWER!')
            elif ans == 'no':
                print(f'Have Fun!')
                return
            else:
                print(f'INVALID ANSWER!')
                
                

city = City('Kimberly', 'Idaho', 1905)
city.info()

