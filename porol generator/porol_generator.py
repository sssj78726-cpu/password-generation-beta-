import random
import sqlite3
import tkinter as tk

letters = 'abcdefghijklmnopqrstuvwxyz'
big_letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
nums = '0123456789'
simvols = '!@#$%&?'



conn = sqlite3.connect('pss.db')
cursor = conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS pss(
id INTEGER PRIMARY KEY,password TEXT)''')


class Show:
    def __init__(self):
        self.hist =[]
    def history_add(self,password):
        self.hist.append(password)
    def Show_hist(self):
        if not self.hist:
            return('none history')
        return '\n'.join(self.hist)
    def delet_hist(self):
        self.hist.clear()


def check_straight(password):
    score = 0
    if len(password) >= 12:
        score +=1
    if any(ch in simvols for ch in password):
        score += 1
    if password not in ['12345678', 'qwerty123', 'password','ABSDEFGH','87654321','11111111','123123123','PaSsw0Rd','microsoft']:
        score += 1
    if  any (ch in nums for ch in password):
        score +=1
    if any(ch in big_letters for ch in password):
        score +=1
    if score <= 2:
        return 'password is bad'
    if score == 3:
        return 'middle pasword'
    else: return 'strong password'


class Password: 
    def __init__(self):
        self.lenght = random.randint(8,16)
    def gen_letter(self):
        char =[]
        for i in range (self.lenght):
            char.append(random.choice(letters + big_letters))
        password = ''.join(char)
        straight = check_straight(password)
        s.history_add(password)
        cursor.execute("INSERT INTO pss (password) VALUES (?)",(password,))
        conn.commit()
        return f'{password}, straight:{straight}'
    def gen_all(self):
        char = []
        for i in range(self.lenght):
            char.append(random.choice(letters + big_letters + nums + simvols ))
        password = ''.join(char)
        straight = check_straight(password)
        s.history_add(password)
        cursor.execute("INSERT INTO pss (password) VALUES (?)",(password,))
        conn.commit()
        return f'{password}, straight:{straight}'
    def gen_nums(self):
        char = []
        for i in range(self.lenght):
            char.append(random.choice(nums))
        password = ''.join(char)
        straight = check_straight(password)
        s.history_add(password)
        cursor.execute("INSERT INTO pss (password) VALUES (?)",(password,))
        conn.commit()
        return f'{password}, straight:{straight}'

s = Show()
root = tk.Tk()
root.geometry('500x400')
root.title('generation password')

def gen():
    try:
       
        p = Password()
        lenght = int(entry_lenght.get())
        if var.get() == 1:
            result = p.gen_letter()
        elif var.get() == 2:
            result = p.gen_all()
        elif var.get() == 3:
            result = p.gen_nums()
        elif var.get() == 4:
            result = s.Show_hist()
        else: result ='unkown choice'

        label_result.config(text = result)
    except Exception as e:
        label_result.config(text = f'error: {e}')

label = tk.Label(root,text ='lenght password')
label.pack()
btn = tk.Button(root,text = 'generate',command=gen)
btn.pack()

btn2 = tk.Button(root,text = 'delete hist',command=s.delet_hist)
btn2.pack()

entry_lenght = tk.Entry(root)
entry_lenght.pack()

var = tk.IntVar()
tk.Radiobutton(root, text = 'just letters', variable=var,value=1).pack()
tk.Radiobutton(root, text = 'all', variable=var,value=2).pack()
tk.Radiobutton(root, text = 'just nums', variable=var,value=3).pack()
tk.Radiobutton(root, text = 'Show history', variable=var,value=4).pack()

label_result = tk.Label(root, text = '')
label_result.pack()
root.mainloop()
conn.close()
