import tkinter as tk
from PIL import ImageTk
from tkinter import ttk, messagebox
import mysql.connector
from tkinter import *


def GetValue(event):
    e1.delete(0, END)
    e2.delete(0, END)
    #e3.delete(0, END)
    #e4.delete(0, END)
    row_id = listBox.selection()[0]
    select = listBox.set(row_id)
    e1.insert(0,select['Roll_no'])
    e2.insert(0,select['Name'])
    #e3.insert(0,select['mobile'])
    #e4.insert(0,select['salary'])
def Add():
    #allow_char= set (
        #("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ") )
    #VALIDATION= set ((e2))
    #if VALIDATION.issubset(allow_char):
       Roll_no = e1.get()
       Name = e2.get()
    #coursename = e3.get()
    #feee = e4.get()
 
       mysqldb=mysql.connector.connect(host="localhost",user="root",password="sai@9077",database="login")
       mycursor=mysqldb.cursor()
 
       try:
        sql = "INSERT INTO  class_data (Roll_no,Name) VALUES (%s, %s)"
        val = (Roll_no,Name)
        mycursor.execute(sql, val)
        mysqldb.commit()
        lastid = mycursor.lastrowid
        messagebox.showinfo("information", " inserted successfully...")
        e1.delete(0, END)
        e2.delete(0, END)
       #e3.delete(0, END)
       #e4.delete(0, END)
        e1.focus_set()
       except Exception as e:
    #else:
       #messagebox.showerror('Error','students from this class can register')
        print(e)
        mysqldb.rollback()
        mysqldb.close()
 
def update():
    Roll_no = e1.get()
    Name = e2.get()
    #coursename = e3.get()
    #feee = e4.get()
    mysqldb=mysql.connector.connect(host="localhost",user="root",password="sai@9077",database="login")
    mycursor=mysqldb.cursor()
 
    try:
       sql = "Update  class_data set Name= %s,Roll_no= %s"
       val = (Name,Roll_no)
       mycursor.execute(sql, val)
       mysqldb.commit()
       lastid = mycursor.lastrowid
       messagebox.showinfo("information", "Record Updated successfully...")
 
       e1.delete(0, END)
       e2.delete(0, END)
       #e3.delete(0, END)
       #e4.delete(0, END)
       e1.focus_set()
 
    except Exception as e:
 
       print(e)
       mysqldb.rollback()
       mysqldb.close()
 
def delete():
    Roll_no = e1.get()
 
    mysqldb=mysql.connector.connect(host="localhost",user="root",password="sai@9077",database="login")
    mycursor=mysqldb.cursor()
 
    try:
    
       sql = "delete from class_data where Roll_no = %s"
       val = (Roll_no,)
       mycursor.execute(sql, val)
       mysqldb.commit()
       lastid = mycursor.lastrowid
       messagebox.showinfo("information", "Record Delete successfully...")
 
       e1.delete(0, END)
       e2.delete(0, END)
       #e3.delete(0, END)
       #e4.delete(0, END)
       e1.focus_set()

    except Exception as e:
 
       print(e)
       mysqldb.rollback()
       mysqldb.close()
 
def show():
        mysqldb = mysql.connector.connect(host="localhost", user="root", password="sai@9077", database="login")
        mycursor = mysqldb.cursor()
        mycursor.execute("SELECT Roll_no,Name FROM class_data")
        records = mycursor.fetchall()
        print(records)
 
        for i, (Roll_no,Name) in enumerate(records, start=1):
            listBox.insert("", "end", values=(Roll_no,Name))
            mysqldb.close()

def Back():
   root.destroy()
   import dashboard
root = Tk()
root.geometry("990x660+50+50")
root.resizable(0,0)
root.title('student data')
#bgImage=ImageTk.PhotoImage(file='book.png')
#bgLabel=Label(root,image=bgImage)
#bgLabel.place(x=0,y=0)
global e1
global e2

tk.Label(root, text="Student information",bg="firebrick1",fg="white", font=(None, 30)).place(x=50, y=50)
 
tk.Label(root, text="Roll_no",fg="firebrick1",font=('oprn sans',14)).place(x=50, y=130)
Label(root, text="Name",fg="firebrick1",font=('oprn sans',14)).place(x=50, y=180)

namevalue = StringVar
e1 = Entry(root,width=20,font=('oprn sans',14))
e1.place(x=150, y=130)
 
e2 = Entry(root,width=20,textvariable=namevalue,font=('oprn sans',14))
e2.place(x=150, y=180)
 

Button(root, text="Add",command = Add,height=3, width= 10,font=('oprn sans',10,'bold'),bg='firebrick1',fg='white').place(x=50, y=250)
Button(root, text="update",command = update,height=3, width= 10,font=('oprn sans',10,'bold'),bg='firebrick1',fg='white').place(x=150, y=250)
Button(root, text="Delete",command = delete,height=3, width= 10,font=('oprn sans',10,'bold'),bg='firebrick1',fg='white').place(x=250, y=250)
 
Backbutton=Button(root, text="BACK",command =Back, width= 9,font=('oprn sans',10,'bold'),bg='firebrick1',fg='white')
Backbutton.place(x=890, y=30)

cols = ('Roll_no', 'Name')
listBox = ttk.Treeview(root, columns=cols, show='headings' )
 
for col in cols:
    listBox.heading(col, text=col)
    listBox.grid(row=1, column=0, columnspan=2)
    listBox.place(x=500, y=100)
 
show()
listBox.bind('<Double-Button-1>',GetValue)
 
root.mainloop() 
 