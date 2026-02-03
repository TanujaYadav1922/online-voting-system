from tkinter import *
from tkinter import filedialog
from PIL import ImageTk, Image
from tkinter import messagebox 
import mysql.connector as connector

def voter():
    whoryou_window.destroy()
    import voter


def backtologin():
    whoryou_window.destroy()
    import login


def gotocandidate():
    whoryou_window.destroy()
    import candidate


whoryou_window = Tk()
whoryou_window.geometry('990x660+50+50')
whoryou_window.configure(bg='PeachPuff2')
whoryou_window.resizable(0, 0)
whoryou_window.title('who are you ')
BgImage = ImageTk.PhotoImage(file='evote-logo.PNG')
bglabel = Label(whoryou_window, image=BgImage)
bglabel.place(x=252, y=80)
frame = Frame(whoryou_window, bg='oldlace')
frame.place(x=340, y=300)

heading = Label(frame, text='Who Are You?', font=(
    'Black', 20, 'bold'), bg='oldlace', fg='black')
heading.grid(row=1, column=0, padx=60, pady=10)

button_browse = Button(frame, text='CANDIDATE', bg='firebrick1', font=('Microsoft Yahei UI Light', 10, 'bold'),
                       width=15, activebackground='firebrick1', activeforeground='firebrick1', command=gotocandidate)
button_browse.grid(row=2, column=0, pady=20)

button_browse = Button(frame, text='VOTER', bg='firebrick1', font=('Microsoft Yahei UI Light', 10, 'bold'),
                       width=15, activebackground='firebrick1', activeforeground='firebrick1', command=voter)
button_browse.grid(row=3, column=0, pady=40)

button_browse = Button(whoryou_window, text='BACK', bg='firebrick1', font=('Microsoft Yahei UI Light', 10, 'bold'),
                       width=10, activebackground='firebrick1', activeforeground='firebrick1', command=backtologin)
button_browse.place(x=30, y=30)
whoryou_window.mainloop()
