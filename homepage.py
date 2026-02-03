from tkinter import *
from PIL import ImageTk

#functionality part
def go():
     home_window.destroy()
     import registration\
          
def goo():
     home_window.destroy()
     import login

def GO():
     home_window.destroy()
     import admin
     
def show():
     home_window.destroy()
     import result

    #gui part
home_window=Tk()
home_window.geometry('701x439+100+100')
home_window.resizable(0,0)
home_window.title('home page')
BgImage=ImageTk.PhotoImage(file='home_page.PNG')
bglabel=Label(home_window,image=BgImage)
bglabel.grid()

adminbutton=Button(home_window,text='Admin',font=('oprn sans',12,'bold'),bg='firebrick1',fg='white',activebackground='firebrick1',activeforeground='white',width=10,command=GO)
adminbutton.place(x=20,y=10)

registerbutton=Button(home_window,text='Register',font=('oprn sans',12,'bold'),bg='firebrick1',fg='white',activebackground='firebrick1',activeforeground='white',width=10,command=go)
registerbutton.place(x=150,y=10)

Loginbutton=Button(home_window,text='Login',font=('oprn sans',12,'bold'),bg='firebrick1',fg='white',activebackground='firebrick1',activeforeground='white',width=10,command=goo)
Loginbutton.place(x=280,y=10)

heading=Label(home_window,text='ONLINE VOTING',font=('Microsoft Yahei UI Light',18,'bold'),bg='skyblue',fg='black')
heading.place(x=100,y=200)

heading=Label(home_window,text='choose brave CR',font=('Microsoft Yahei UI Light',10,'bold'),bg='skyblue',fg='black')
heading.place(x=135,y=240)

result=Button(home_window,text='Result',font=('oprn sans',12,'bold'),bg='firebrick1',fg='white',activebackground='firebrick1',activeforeground='white',width=10,command=show)
result.place(x=400,y=10)

home_window.mainloop()