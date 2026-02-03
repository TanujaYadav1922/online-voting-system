from tkinter import *
from tkinter import messagebox
from PIL import ImageTk
import pymysql
import mysql.connector as connector

con=connector.connect(host='localhost',user='root',password='sai@9077',database='login') 
cur=con.cursor()
#functionality part
def login_page():
    signup_window.destroy()
    import login

         
def connect_database():
    con=connector.connect(host='localhost',user='root',password='sai@9077',database='login') 
    cur=con.cursor()
    Roll_no=Roll_noentry.get()
    Name=usernamentry.get()
    sql= "SELECT * FROM class_data WHERE Roll_no=%s and Name=%s"
    cur.execute(sql,[(Roll_no),(Name)])
    result=cur.fetchall()
   

    if Roll_noentry.get()=='' or usernamentry.get()=='' or passwordentry.get()=='' or confirmpasswordentry.get()=='':
       messagebox.showerror('Error','All Fields Are Required')
    elif passwordentry.get()!=confirmpasswordentry.get():  
       messagebox.showerror('Error','Password Mismatch')
    elif check.get()==0:
       messagebox.showerror('Error','Please accept terms and conditions')
    elif result:
          #result:
          cur.execute("insert into reg_table (Roll_no,username,password)values(%s,%s,%s)",
                      (
                        Roll_noentry.get(),
                        usernamentry.get(),
                        passwordentry.get()
                        ))
          messagebox.showinfo('Success','registration successfull')
          con.commit()
          con.close()
       
    else:
          messagebox.showerror('Error','students from this class can register')
          

        
#gui part
signup_window=Tk()
signup_window.geometry('990x660+50+50')
signup_window.resizable(0,0)
signup_window.title('Signup Page')
BgImage=ImageTk.PhotoImage(file='bg.jpg')
bglabel=Label(signup_window,image=BgImage)
bglabel.grid()

frame=Frame(signup_window,bg='white')
frame.place(x=554,y=100)

heading=Label(frame,text='CREATE AN ACCOUNT',font=('Microsoft Yahei UI Light',18,'bold'),bg='white',fg='firebrick1')
heading.grid(row=0,column=0,padx=10,pady=10)

Roll_nolabel=Label(frame,text='Roll_no',font=('Microsoft Yahei UI Light',10,'bold'),bg='white',fg='firebrick1')
Roll_nolabel.grid(row=1,column=0,sticky='w',padx=1)

Roll_noentry=Entry(frame,font=('Microsoft Yahei UI Light',14,'bold'),bd=0,fg='white',bg='firebrick1',width=22)
Roll_noentry.grid(row=2,column=0,sticky='w',padx=2)

usernamelabel=Label(frame,text='Name',font=('Microsoft Yahei UI Light',10,'bold'),bg='white',fg='firebrick1')
usernamelabel.grid(row=3,column=0,sticky='w',padx=1)

usernamentry=Entry(frame,font=('Microsoft Yahei UI Light',14,'bold'),bd=0,fg='white',bg='firebrick1',width=22)
usernamentry.grid(row=4,column=0,sticky='w',padx=2,pady=(2,0))

passwordlabel=Label(frame,text='Password',font=('Microsoft Yahei UI Light',10,'bold'),bg='white',fg='firebrick1')
passwordlabel.grid(row=5,column=0,sticky='w',padx=1)

#password=StringVar
passwordentry=Entry(frame,font=('Microsoft Yahei UI Light',14,'bold'),show='*',bd=0,fg='white',bg='firebrick1',width=22)
passwordentry.grid(row=6,column=0,sticky='w',padx=2,pady=(2,0))

confirmpasswordlabel=Label(frame,text='Confirm Password',font=('Microsoft Yahei UI Light',10,'bold'),bg='white',fg='firebrick1')
confirmpasswordlabel.grid(row=7,column=0,sticky='w',padx=1)


confirmpasswordentry=Entry(frame,font=('Microsoft Yahei UI Light',14,'bold'),show='*',bd=0,fg='white',bg='firebrick1',width=22)
confirmpasswordentry.grid(row=8,column=0,sticky='w',padx=2,pady=(2,0))

check=IntVar()
termsandconditions=Checkbutton(frame,text='I agree to the terms and conditions',font=('Microsoft Yahei UI Light',10,'bold'),fg='firebrick1',bg='white',activebackground='white',activeforeground='firebrick1',cursor='hand2',variable=check)
termsandconditions.grid(row=9,column=0,padx=2,pady=5,sticky='w')

signupbutton=Button(frame,text='Signup',font=('oprn sans',16,'bold'),bg='firebrick1',fg='white',activebackground='firebrick1',activeforeground='white',width=12,command=connect_database)
signupbutton.grid(row=10,column=0,pady=(2,2))

alreadyhavelabel=Label(frame,text='Already have an account',font=('Open Sans',9),bg='white',fg='firebrick1')
alreadyhavelabel.grid(row=11,column=0,sticky='w',padx=2,pady=20)

loginbutton=Button(frame,text='Login',bd=0,bg='white',activebackground='white',cursor='hand2',font=('Microsoft Yahei UI Light',9,'bold underline'),fg='blue',activeforeground='blue',command=login_page)
loginbutton.place(x=150,y=375)

signup_window.mainloop()