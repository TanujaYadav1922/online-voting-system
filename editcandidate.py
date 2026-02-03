from tkinter import *
import tkinter as tk
from PIL import ImageTk,Image
from tkinter import filedialog
from tkinter import ttk, messagebox
import mysql.connector as connector




def GetValue(event):
    e1.delete(0, END)
    e2.delete(0, END)
    e3.delete(0, END)
    e4.delete(0, END)
    image_entry.delete(0, END)
    row_id = listBox.selection()[0]
    select = listBox.set(row_id)
    e1.insert(0,select['Roll_no'])
    e2.insert(0,select['Name'])
    e3.insert(0,select['position'])
    e4.insert(0,select['description'])
    image_entry.insert(0,select['description'])

def Add():
    con=connector.connect(host='localhost',user='root',password='sai@9077',database='login') 
    cur=con.cursor()
    Roll_no = e1.get()
    Name = e2.get()
    position = e3.get()
    description = e4.get()
    photo = image_entry.get()
    sql= "SELECT * FROM class_data WHERE Roll_no=%s and Name=%s"
    cur.execute(sql,[(Roll_no),(Name)])
    result=cur.fetchall()
    if result:
       
       con=connector.connect(host="localhost",user="root",password="sai@9077",database="login")
       cur=con.cursor()
 
    #try:
       sql = "INSERT INTO  candidate_table (Roll_no,Name,position,description,photo) VALUES (%s, %s, %s, %s, %s)"
       val = (Roll_no,Name,position,description,photo)
       cur.execute(sql, val)
       con.commit()
       lastid = cur.lastrowid
       messagebox.showinfo("information", " inserted successfully...")
       e1.delete(0, END)
       e2.delete(0, END)
       e3.delete(0, END)
       e4.delete(0, END)
       image_entry.delete(0, END)
       e1.focus_set()
    #except Exception as e:
    else:
        messagebox.showinfo("error", "you are not eligible") 
       #print(e)
       #cur.rollback()
       #cur.close()
 
def update():
    Roll_no = e1.get()
    name = e2.get()
    position = e3.get()
    description = e4.get()
    photo = image_entry.get()
    #coursename = e3.get()
    #feee = e4.get()
    con=connector.connect(host="localhost",user="root",password="sai@9077",database="login")
    cur=con.cursor()
    try:
       sql = "Update candidate_table set Name= %s,Roll_no= %s,position= %s,description= %s,photo= %s"
       val = (name,Roll_no,position,description,photo)
       cur.execute(sql, val)
       con.commit()
       lastid = cur.lastrowid
       messagebox.showinfo("information", "Record Updated successfully...")
 
       e1.delete(0, END)
       e2.delete(0, END)
       e3.delete(0, END)
       e4.delete(0, END)
       image_entry.delete(0, END)
       e1.focus_set()
 
    except Exception as e:
 
       print(e)
    con.rollback()
    con.close()

def delete():
    Roll_no = e1.get()
 
    con=connector.connect(host="localhost",user="root",password="Root@Pass123",database="login")
    cur=con.cursor()
    try:
    
       sql = "delete from candidate_table where Roll_no = %s"
       val = (Roll_no,)
       cur.execute(sql, val)
       con.commit()
       lastid = cur.lastrowid
       messagebox.showinfo("information", "Record Delete successfully...")
 
       e1.delete(0, END)
       e2.delete(0, END)
       e3.delete(0, END)
       e4.delete(0, END)
       image_entry.delete(0, END)
       e1.focus_set()

    except Exception as e:
 
       print(e)
       con.rollback()
       con.close()

def show():
        con =connector.connect(host="localhost", user="root", password="sai@9077", database="login")
        cur = con.cursor()
        cur.execute("SELECT Roll_no,Name,position,description,photo FROM candidate_table")
        records = cur.fetchall()
        print(records)

        for i, (Roll_no,name,position,description,photo) in enumerate(records, start=1):
            listBox.insert("", "end",val=(Roll_no,name,position,description,photo))
            con.close()

def selectPic():
    global img
    filename=filedialog.askopenfilename(initialdir="/images",title="select image",filetype=(("png images",".png"),("jpg images",".jpg")))
    img=Image.open(filename)
    img=img.resize((200,150),Image.LANCZOS)
    img=ImageTk.PhotoImage(img)
    img_show['image']=img
    image_entry.insert(0,filename)

def Back():
    root.destroy()
    import dashboard


root = Tk()
root.geometry("990x660+50+50")
root.resizable(0,0)
root.title('edit candidate data')
#bgImage=ImageTk.PhotoImage(file='book.png')
#bgLabel=Label(root,image=bgImage)
#bgLabel.place(x=0,y=0)
global e1
global e2
global e3
global e4
global image_entry
tk.Label(root, text="candidate info",bg="firebrick1",fg="white", font=(None, 30)).place(x=100, y=20)
 
tk.Label(root, text="Roll_no",fg="firebrick1",font=('oprn sans',14)).place(x=30, y=100)
Label(root, text="Full Name",fg="firebrick1",font=('oprn sans',14)).place(x=30, y=140)
Label(root, text="position",fg="firebrick1",font=('oprn sans',14)).place(x=30, y=180)
Label(root, text="description",fg="firebrick1",font=('oprn sans',14)).place(x=30, y=220)
Label(root, text="Image",fg="firebrick1",font=('oprn sans',14)).place(x=30, y=260)
 
e1 = Entry(root,width=20,font=('oprn sans',14))
e1.place(x=150, y=100)
 
e2 = Entry(root,width=20,font=('oprn sans',14))
e2.place(x=150, y=140)
 
e3 = Entry(root,width=20,font=('oprn sans',14))
e3.place(x=150, y=180)
 
e4 = Entry(root,width=20,font=('oprn sans',14))
e4.place(x=150, y=220)

image_entry = Entry(root,width=20,font=('oprn sans',14))
image_entry.place(x=150, y=260)

img_show=Label(root)
img_show.place(x=400,y=100)

button_browse=Button(root,text='select',bg='firebrick1',activeforeground='firebrick1',font=('Microsoft Yahei UI Light',10,'bold'),activebackground='firebrick1',command=selectPic)
button_browse.place(x=30,y=310)

Button(root, text="Add",height=3, width= 10,font=('oprn sans',10,'bold'),bg='firebrick1',fg='white',command=Add).place(x=620, y=100)
Button(root, text="update",height=3, width= 10,font=('oprn sans',10,'bold'),bg='firebrick1',fg='white',command=update).place(x=620, y=180)
Button(root, text="Delete",height=3, width= 10,font=('oprn sans',10,'bold'),bg='firebrick1',fg='white',command=delete).place(x=620, y=260)
 
backbutton=Button(root,text='Back',bg='firebrick1',activeforeground='firebrick1',width=8,font=('Microsoft Yahei UI Light',10,'bold'),activebackground='firebrick1',command=Back)
backbutton.place(x=900,y=30)
cols = ('Roll_no', 'name', 'position', 'description', 'photo')
listBox = ttk.Treeview(root, columns=cols, show='headings' )
 
for col in cols:
    listBox.heading(col, text=col)
    listBox.grid(row=1, column=0, columnspan=2)
    listBox.place(x=10, y=350)
 
show()
listBox.bind('<Double-Button-1>',delete)
 
root.mainloop() 
 