from tkinter import *
from tkinter import messagebox
from PIL import ImageTk


def user_enter(event):
    if usernameEantry.get()=='Username':
          usernameEantry.delete(0,END)

def password_enter(event):
    if passwordEantry.get()=='Password':
        passwordEantry.delete(0,END)
def submit():
    if usernameEantry.get()== "admin" and passwordEantry.get()=="1234":
       admin_window.destroy()
       import dashboard
    else:
       messagebox.showerror('Error','username or password is incorrect')

def backtohome():
    admin_window.destroy()
    import homepage

#gui part
admin_window=Tk()
admin_window.geometry('990x660+50+50')
admin_window.configure(bg='PeachPuff2')
admin_window.resizable(0,0)
admin_window.title('admin page')
bgImage=ImageTk.PhotoImage(file='admin2.png')
bgLabel=Label(admin_window,image=bgImage)
bgLabel.place(x=0,y=0)

heading=Label(admin_window,text='ADMIN',font=('Black',20,'bold'),bg='PeachPuff2',fg='black')
heading.place(x=430,y=200)
usernameEantry=Entry(admin_window,width=20,font=('Microsoft Yahei UI Light',16,'bold'),bd=0,fg='firebrick1')
usernameEantry.place(x=350,y=250)
usernameEantry.insert(0,'Username')
usernameEantry.bind('<FocusIn>',user_enter)

passwordEantry=Entry(admin_window,width=20,font=('Microsoft Yahei UI Light',16,'bold'),show='*',bd=0,fg='firebrick1')
passwordEantry.place(x=350,y=300)
passwordEantry.insert(0,'Password')
passwordEantry.bind('<FocusIn>',password_enter)

submitbutton=Button(admin_window,text='submit',font=('oprn sans',16,'bold'),bg='firebrick1',fg='white',activebackground='firebrick1',activeforeground='white',width=12,command=submit)
submitbutton.place(x=385,y=360)

button_browse=Button(admin_window,text='BACK',bg='firebrick1',font=('Microsoft Yahei UI Light',10,'bold'),width=10,activebackground='firebrick1',activeforeground='firebrick1',command=backtohome)
button_browse.place(x=770,y=550)
admin_window.mainloop()