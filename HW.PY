from tkinter import Tk,Label,Button,Text,END
from datetime import date

root = Tk()
root.title('home work for day 36 project')
root.geometry('500x500')

Lbl1 = Label(text='\nhey there its me jinay today I learned whatre is tkinter and few functions such as date time function',fg='gold',bg='black')
Lbl2 = Label(text='\nsee I can do a magic I can say the cureent time and date of your systenm just click on the button',bg='black',fg='white')
btn = Button(text='click me',bg='black',fg='darkblue',)
text_box = Text(height=1)
text_box.insert(END, str(date.today()))

Lbl1.pack()
Lbl2.pack()
btn.pack()
text_box.pack()

root.mainloop()