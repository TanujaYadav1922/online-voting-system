from tkinter import *
from tkinter import filedialog
from PIL import ImageTk, Image
from tkinter import messagebox
import mysql.connector as connector

def selectPic():
    global img
    filename=filedialog.askopenfilename(initialdir="/images",title="select image",filetype=(("png images",".png"),("jpg images",".jpg")))
    img=Image.open(filename)
    img=img.resize((200,150),Image.LANCZOS)
    img=ImageTk.PhotoImage(img)
    img_show['image']=img
    image_entry.insert(0,filename)

def submit():
    if nameentry.get()=='' or positionentry.get()=='' or discriptionentry.get()=='' :
       messagebox.showerror('Error','All Fields Are Required')
    elif check.get()==0:
       messagebox.showerror('Error','Please accept terms and conditions')   
    #elif check.get()==0:
       #messagebox.showerror('Error','Please accept terms and conditions')
    else:
       try:
          con=connector.connect(host='localhost',user='root',password='sai@9077',database='login') 
          cur=con.cursor()
          cur.execute("insert into candidate_table (Roll_no,name,position,description,photo)values(%s,%s,%s,%s,%s)",
                      (
                        Rollnoentry.get(),
                        nameentry.get(),
                        positionentry.get(),
                        discriptionentry.get(),
                        image_entry.get()
                        ))
          messagebox.showinfo('Success','Done')
          con.commit()
          con.close()
       except Exception as es:
          messagebox.showerror('Error','something wrong')
          
def backtowhoryou():
   candidate_window.destroy()
   import whoryou

#button_browse['command']=selectPic
candidate_window=Tk()
candidate_window.geometry('990x660+50+50')
candidate_window.configure(bg='PeachPuff2')
candidate_window.resizable(0,0)
candidate_window.title('Candidate Page')



frame=Frame(candidate_window,bg='oldlace')
frame.place(x=340,y=50)

heading=Label(frame,text='CANDIDATE PAGE',font=('Black',20,'bold'),bg='oldlace',fg='black')
heading.grid(row=0,column=0,padx=10,pady=10)

Rollnolabel=Label(frame,text='ROLL_NO',font=('Microsoft Yahei UI Light',10,'bold'),bg='oldlace',fg='black')
Rollnolabel.grid(row=1,column=0,sticky='w',padx=1)

Rollnoentry=Entry(frame,font=('Microsoft Yahei UI Light',14,'bold'),fg='black',bg='white',width=22)
Rollnoentry.grid(row=2,column=0,sticky='w',padx=2)

namelabel=Label(frame,text='FULL NAME',font=('Microsoft Yahei UI Light',10,'bold'),bg='oldlace',fg='black')
namelabel.grid(row=3,column=0,sticky='w',padx=1)

nameentry=Entry(frame,font=('Microsoft Yahei UI Light',14,'bold'),fg='black',bg='white',width=22)
nameentry.grid(row=4,column=0,sticky='w',padx=2)

positionlabel=Label(frame,text='POSITION',font=('Microsoft Yahei UI Light',10,'bold'),bg='oldlace',fg='black')
positionlabel.grid(row=5,column=0,sticky='w',padx=1)

positionentry=Entry(frame,font=('Microsoft Yahei UI Light',14,'bold'),fg='black',bg='white',width=22)
positionentry.grid(row=6,column=0,sticky='w',padx=2,pady=(1,0))

#menu= StringVar()
#menu.set("CR")
#dropp= OptionMenu(frame, menu,"CR")
#dropp.configure(bg='white',font=('Microsoft Yahei UI Light',14,'bold'),fg='black',width=5,height=1)
#dropp.grid(row=6,column=0,sticky='w',padx=2,pady=(1,0))

discriptionlabel=Label(frame,text='DESCRIPTION',font=('Microsoft Yahei UI Light',10,'bold'),bg='oldlace',fg='black')
discriptionlabel.grid(row=7,column=0,sticky='w',padx=1)

discriptionentry=Entry(frame,font=('Microsoft Yahei UI Light',14,'bold'),fg='black',bg='white',width=22)
discriptionentry.grid(row=8,column=0,sticky='w',padx=2,pady=(2,0))

imagelabel=Label(frame,text='SELECT IMAGE',font=('Microsoft Yahei UI Light',10,'bold'),bg='oldlace',fg='black')
imagelabel.grid(row=9,column=0,sticky='w',pady=0)

image_entry=Entry(frame,font=('Microsoft Yahei UI Light',10,'bold'))
image_entry.grid(row=10,column=0,sticky='w')

img_show=Label(frame)
img_show.grid(row=11,column=0,sticky='w',columnspan='2')

button_browse=Button(frame,text='select',bg='firebrick1',activeforeground='firebrick1',font=('Microsoft Yahei UI Light',10,'bold'),activebackground='firebrick1',command=selectPic)
button_browse.grid(row=12,column=0,sticky='w',columnspan='2',pady=10)

button_browse=Button(candidate_window,text='BACK',bg='firebrick1',font=('Microsoft Yahei UI Light',10,'bold'),width=10,activeforeground='firebrick1',activebackground='firebrick1',command=backtowhoryou)
button_browse.place(x=30,y=30)

check=IntVar()
termsandconditions=Checkbutton(frame,text='I agree to the terms and conditions',font=('Microsoft Yahei UI Light',10,'bold'),fg='black',bg='oldlace',activebackground='white',activeforeground='oldlace',cursor='hand2',variable=check)
termsandconditions.grid(row=13,column=0,padx=2,pady=5,sticky='w')

submitbutton=Button(frame,text='SUBMIT',font=('oprn sans',16,'bold'),bg='firebrick1',fg='white',activebackground='firebrick1',activeforeground='firebrick1',width=12,command=submit)
submitbutton.grid(row=14,column=0,pady=(2,2)) 

candidate_window.mainloop()
