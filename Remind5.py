class ProgLang:
    def __init__(self, name, current_version):
        self.name = name
        self.current_version = current_version

    def display_info(self):
        print(f'Programming Language: {self.name}')
        print(f'Current Version: {self.current_version if self.current_version else "N/A"}\n')
PL1 = ProgLang('Python', '3.15.2')
PL1.display_info()

PL2 = ProgLang('Java', '20.0.1')
PL2.display_info()

PL3 = ProgLang('C++', 'C++23')
PL3.display_info()