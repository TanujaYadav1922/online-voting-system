from tkinter import *
from PIL import ImageTk
from tkinter import messagebox
import pymysql
import mysql.connector as connector

#functionality part
def candidate():
    dashboard.destroy()
    import editcandidate

def studentdata():
    dashboard.destroy()
    import stdata

def logout():
    dashboard.destroy()
    import admin


#gui part
dashboard=Tk()
dashboard.geometry('990x660+50+50')
dashboard.configure(bg='PeachPuff2')
dashboard.resizable(0,0)
dashboard.title('dashboard page')

frame=Frame(dashboard,bg='firebrick1',width=500)
frame.place(x=430,y=240)

heading = Label(dashboard,text='dashboard', font=('Microsoft Yahei UI Light',12,'bold'), width=99,fg='black',bg='green')
heading.place(x=0,y=0)

logoutbutton = Button(dashboard,text='Logout',font=('Georgia',15), width=10,height=2, fg='black',bg='firebrick1',command=logout)
logoutbutton.place(x=850,y=30)

edit = Label(frame,text='You can edit', font=('Microsoft Yahei UI Light',25,'bold'),fg='white',bg='firebrick1')
edit.grid(row=0,column=0,pady=10,padx=10)

candidatebutton = Button(frame,text='Candidate',width=20,fg='black',bg='white',font=20,command=candidate)
candidatebutton.grid(row=1,column=0,pady=10,padx=10)

studentdatabutton = Button(frame,text='Student data',width=20,fg='black',bg='white',font=20,command=studentdata)
studentdatabutton.grid(row=3,column=0,columnspan=5,padx=10,pady=10)

dashboard.mainloop()