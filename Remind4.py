class Device:
    def __init__ (self, name, device_type, screen_size=None):
        self.name = name
        self.device_type = device_type
        self.screen_size = screen_size

    def display_info(self):
        print(f'Device Name: {self.name}')
        print(f'Device Type: {self.device_type}')
        print(f'Screen Size: {self.screen_size if self.screen_size else "N/A"}')

    def power(self):
        power = input("Do you want to turn on the device? (yes/no): ")
        while True:
            if power == 'yes' or power == 'y':
                print(f'{self.name} is now ON.')
                break
            elif power == 'no' or power == 'n':
                print(f'{self.name} is now OFF.')
                break
            elif power != 'yes' and power != 'no' and power != 'y' and power != 'n':
                print("Invalid input. Please enter 'yes' or 'no'.")
                power = input("Do you want to turn on the device? (yes/no): ")



Device1 = Device("Smartphone", "Mobile", 6.1)
Device1.display_info()
Device1.power()


Device2 = Device("Laptop", "Computer", 16)
Device2.display_info()
Device2.power()

Device3 = Device('Smartwatch', 'Wearable', 1.7)
Device3.display_info() 
Device3.power()

Device4 = Device('Smart TV', 'Entertainment', 55)
Device4.display_info()
Device4.power()

class Tablet(Device):
    def __init__(self, name, device_type, screen_size):
        super().__init__(name, device_type, screen_size)
        self.screen_size = screen_size


Tablet1 = Tablet("iPad", "Tablet", 10.2)
Tablet1.display_info()
Tablet1.power()

Tablet2 = Tablet("Samsung Galaxy Tab", "Tablet", 11.0)
Tablet2.display_info()
Tablet2.power()

class SmartSpeaker(Device):
    def __init__(self, name, device_type):
        super().__init__(name, device_type)

    def play_music(self):
        print(f"{self.name} is playing music.")

    def set_alarm(self):
        print(f"Alarm set on {self.name}.")

Speaker1 = SmartSpeaker("Amazon Echo", "Smart Speaker")
Speaker1.display_info()
Speaker1.power()
Speaker1.play_music()   
Speaker1.set_alarm()

Speaker2 = SmartSpeaker("Google Nest", "Smart Speaker")
Speaker2.display_info()
Speaker2.power()
Speaker2.play_music()
Speaker2.set_alarm()