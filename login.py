from tkinter import *
from PIL import ImageTk
from tkinter import messagebox
import pymysql
import mysql.connector as connector
import User

# functionality part


def log():
    con = connector.connect(host='localhost', user='root',
                            password='sai@9077', database='login')
    mycursor = con.cursor()
    Username = usernameEantry.get()
    Password = passwordEantry.get()

    sql = "SELECT * FROM reg_table WHERE Username=%s and Password=%s"
    mycursor.execute(sql, [(Username), (Password)])
    result = mycursor.fetchall()
    if result:
        messagebox.showinfo("login successful")
        login_window.destroy()
        User.currentUser = result
        import whoryou
    else:
        messagebox.showerror('Error', 'invalid username or password')

def hide():
    openeye.config(file='closeye.png')
    passwordEantry.config(show='*')
    Eyebutton.config(command=show)


def show():
    openeye.config(file='openeye.png')
    passwordEantry.config(show='')
    Eyebutton.config(command=hide)


def user_enter(event):
    if usernameEantry.get() == 'Name':
        usernameEantry.delete(0, END)


def password_enter(event):
    if passwordEantry.get() == 'Password':
        passwordEantry.delete(0, END)


def createnewaccount():
    login_window.destroy()
    import registration


# gui part
login_window = Tk()
login_window.geometry('990x660+50+50')
login_window.resizable(0, 0)
login_window.title('Login Page')
bgImage = ImageTk.PhotoImage(file='bg.jpg')
bgLabel = Label(login_window, image=bgImage)
bgLabel.place(x=0, y=0)

heading = Label(login_window, text='USER LOGIN', font=(
    'Microsoft Yahei UI Light', 24, 'bold'), bg='white', fg='firebrick1')
heading.place(x=605, y=120)

usernameEantry = Entry(login_window, width=20, font=(
    'Microsoft Yahei UI Light', 16, 'bold'), bd=0, fg='firebrick1')
usernameEantry.place(x=565, y=200)
usernameEantry.insert(0, 'Name')
usernameEantry.bind('<FocusIn>', user_enter)
frame1 = Frame(login_window, width=250, height=2,
               bg='firebrick1').place(x=565, y=228)

passwordEantry = Entry(login_window, width=20, font=(
    'Microsoft Yahei UI Light', 16, 'bold'), show='*', bd=0, fg='firebrick1')
passwordEantry.place(x=565, y=260)
passwordEantry.insert(0, 'Password')
passwordEantry.bind('<FocusIn>', password_enter)
frame2 = Frame(login_window, width=250, height=2,
               bg='firebrick1').place(x=565, y=288)

openeye = ImageTk.PhotoImage(file='openeye.png')
Eyebutton = Button(login_window, image=openeye, bd=0, bg='white',
                   activebackground='white', cursor='hand2', command=hide)
Eyebutton.place(x=800, y=260)

# Forgetbutton=Button(login_window,text='Forget password?',bd=0,bg='white',activebackground='white',cursor='hand2',font=('Microsoft Yahei UI Light',12,'bold'),fg='firebrick1',activeforeground='firebrick1')
# Forgetbutton.place(x=670,y=290)

Loginbutton = Button(login_window, text='Login', font=('oprn sans', 16, 'bold'), bg='firebrick1', fg='white',
                     activebackground='firebrick1', activeforeground='white', width=12, command=log).place(x=620, y=350)

orbutton = Label(login_window, text='---------------OR---------------',
                 font=('Open Sans', 15), fg='firebrick1', bg='white').place(x=580, y=400)

signuplabel = Label(login_window, text='Dont have an account?', font=(
    'Open Sans', 9), bg='white', fg='firebrick1')
signuplabel.place(x=560, y=500)

Newaccountbutton = Button(login_window, text='create new account', bd=0, bg='white', activebackground='white', cursor='hand2', font=(
    'Microsoft Yahei UI Light', 9, 'bold underline'), fg='blue', activeforeground='blue', command=createnewaccount)
Newaccountbutton.place(x=700, y=498)


login_window.mainloop()
