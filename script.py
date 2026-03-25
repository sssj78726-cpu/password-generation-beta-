import random
import sqlite3

conn = sqlite3.connect('pas.db')
cursor = conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS pas(
id INTEGER PRIMARY KEY,password TEXT)''')



letters = 'absdefghijklmnopqrstuvwxyz'
big_letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYS'
nums = '0123456789'
simvols = '!@#$%&'

class Show:
    def __init__(self):
        self.hist =[]
    def history_add(self,password):
        self.hist.append(password)
    def Show_hist(self):
        for e in self.hist:
            print(e)
s = Show()

class Password:
    def __init__(self):
        self.leght = random.randint(8,12)
    def gen_letter(self):
        char =[]
        for i in range (self.leght):
            char.append(random.choice(letters + big_letters))
        password = ''.join(char)
        s.history_add(password)
        cursor.execute("INSERT INTO pas (password) VALUES (?)",(password,))
        return password
    def gen_all(self):
        char = []
        for i in range(self.leght):
            char.append(random.choice(letters + big_letters + nums + simvols ))
        password = ''.join(char)
        s.history_add(str(password))
        cursor.execute("INSERT INTO pas (password) VALUES (?)",(password,))
        return password
    def gen_nums(self):
        char = []
        for i in range(self.leght):
            char.append(random.choice(nums))
        password = ''.join(char)
        s.history_add(password)
        cursor.execute("INSERT INTO pas (password) VALUES (?)",(password,))
        return password

while True:
    quest = int(input('wht is add?(1.letters/2.all/3.nums/4.exit/5.show history    )'))
    p = Password()
    if quest == 1:
        print(p.gen_letter())
    elif quest == 2:
        print(p.gen_all())
    elif quest == 3:
        print(p.gen_nums())
    elif quest == 4:
        break
    elif quest == 5:
        s.Show_hist()
    else: print('unkown num')
conn.close()
