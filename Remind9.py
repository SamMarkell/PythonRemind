class Weather:
    def __init__(self, condition, temperature):
        self.condition = condition
        self.temperature = temperature
    def Conditions(self):
        while True:
            cond = input(f'Would you like to see the current conditions? (yes/no)\n')
            if cond == 'yes':
                print(f'Current Condition: {self.condition}\n')
                return
            elif cond == 'no':
                print('I guess you wont know the current conditions.\n')
                return
            else:
                print('INVALID\n')
    def Temperature(self):
        while True:
            temp = input(f'Would you like to see the current temperature? (yes/no)\n')
            if temp == 'yes':
                print(f'Current Temperature: {self.temperature} degrees Fahrenheit\n')
                return
            elif temp == 'no':
                print('I guess you wont know the current temperature.\n')
                return
            else:
                print('INVALID\n')


snow = Weather('Snow', 13)
snow.Conditions()
snow.Temperature()

wind = Weather('Windy', 54)
wind.Conditions()
wind.Temperature()

rain = Weather('Rain', 65)
rain.Conditions()
rain.Temperature()