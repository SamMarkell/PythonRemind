class Games:
    def __init__(self, title, platform):
        self.title = title
        self.platform = platform
    def getgamedetails(self):       
        while True:
            get = input(f'Would you like to get the game details? (yes/no) ')
            if get == 'yes':
                while True:
                    getinfo = input(f'Would you like to get the title or the platform the game runs on? (title/platform/both) ')
                    if getinfo == 'title':
                        print(f'Title: {self.title}\n')
                        return
                    elif getinfo == 'platform':
                        print(f'Platform: {self.platform}\n')
                        return
                    elif getinfo == 'both':
                        print(f'Title: {self.title}')
                        print(f'Platform: {self.platform}\n')
                        return
                    else: print(f'Invalid\n')
            elif get == 'no':
                print(f'Have fun without your damn game!\n')
                return
            else:
                print(f'Invalid\n')
                

game1 = Games('The Legend of Zelda: Ocarina of Time', 'Nintendo Switch 2')
game1.getgamedetails()

game2 = Games('Super Mario Odyssey', 'Nintendo Switch')
game2.getgamedetails()

game3 = Games('Disney Dreamlight Valley', 'PlayStation 5')
game3.getgamedetails()
