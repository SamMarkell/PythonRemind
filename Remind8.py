class Supplies:
    def __init__(self, tool, purpose):
        self.tool = tool
        self.purpose = purpose
    def getinfo(self):
        while True:
            answer = input(f'Would you like to get the info about this tool? (yes/no) ')
            if answer == 'yes':
                while True:
                    choice = input(f'Would you like the tool itself or its purpose? (tool/purpose/both) ')
                    if choice == 'tool':
                        print(f'Tool: {self.tool}\n')
                        return
                    elif choice == 'purpose':
                        print(f'Purpose: {self.purpose}\n')
                        return
                    elif choice == 'both':
                        print(f'Tool: {self.tool}')
                        print(f'Purpose: {self.purpose}\n')
                        return
                    else:
                        print(f'Invalid')
            elif answer == 'no': 
                print(f'Have fun without your tools!\n')
                return
            else:
                print(f'Invalid')

# supply1 = Supplies('Stapler', 'Bind papers together')
# supply1.getinfo()

# supply2 = Supplies('Scissors', 'Cuts paper')
# supply2.getinfo()

# supply3 = Supplies('Pencil', 'Writes words on paper')
# supply3.getinfo()

tool = input('Name a tool: ')
purpose = input('Name the purpose: ')

supply = Supplies(tool, purpose)
supply.getinfo()