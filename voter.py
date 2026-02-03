from tkinter import *
from PIL import ImageTk, Image
from io import BytesIO
import tkinter as tk
import io
import time
import os
import mysql.connector as connector
from tkinter import messagebox
from pathlib import Path
import User

conn = connector.connect(host='localhost', user='root',
                         password='sai@9077', database='login')
c = conn.cursor()
display = c.execute("SELECT * FROM candidate_table")
rows = c.fetchall()
# user = User.currentUser[0][0]
# print(user)


voter_window = Tk()
voter_window.state('zoomed')
voter_window.resizable(False, False)
voter_window.title('Cast Vote')
voter_window.configure(bg='lavender',)


radio = StringVar()
selected = ""


def sel():
    selected = str(radio.get())
    print(type(selected))
    print(selected)


def vote():
    selected_candidate = str(radio.get())

    conn = connector.connect(host='localhost', user='root',
                             password='sai@9077', database='login')
    c = conn.cursor()

    c.execute("SELECT voted FROM reg_table WHERE Roll_no = %s",
            #   [(user)])
    )
    row = c.fetchone()

    if row is not None and row[0] is not None:
        messagebox.showerror("Error", "You have already voted.")
    else:
        # print(user)
        c.execute("UPDATE reg_table SET voted = %s WHERE Roll_no = %s",
                  [(selected_candidate)
                #    , (user)])
        ])
        conn.commit()
        messagebox.showinfo("Success", "Your vote has been recorded.")
    

    conn.commit()
    conn.close()


heading = Label(voter_window, text='VOTE  FOR  THE  BEST 🗳️', font=(
    'Impact', 50, 'bold'), bg='lavender', fg='black')
heading.place(x=500, y=0)

heading = Label(voter_window, text='Candidate List', font=(
    'MV Boli', 35, 'underline', 'bold'), bg='lavender', fg='black')
heading.place(x=600, y=90)

votebutton = Button(voter_window, text='vote', font=('curlz MT', 16, 'bold'), bg='black',
                    fg='white', activebackground='light sea green', activeforeground='black', width=7, command=vote)
votebutton.place(x=750, y=750)

frameCnt = 9
frames = [PhotoImage(file='h.gif', format='gif -index %i' % (i))
          for i in range(frameCnt)]


def update(ind):

    frame = frames[ind]
    ind += 1
    if ind == frameCnt:
        ind = 0
    label.configure(image=frame)
    voter_window.after(100, update, ind)


label = Label(voter_window)
label.place(x=0, y=0)

voter_window.after(0, update, 0)

table = tk.Frame(voter_window)
table = Frame(voter_window, bg='snow',
              highlightbackground="navy", highlightthickness=2)
table.place(x=390, y=160)

tk.Label(table, bg="snow", text="ROLL NO.",
         font="georgia").grid(row=0, column=0)
tk.Label(table, bg="snow", text="NAME", font="georgia").grid(row=0, column=1)
tk.Label(table, bg="snow", text="POSITION",
         font="georgia").grid(row=0, column=2)
tk.Label(table, bg="snow", text="DESCRIPTION",
         font="georgia").grid(row=0, column=3)
tk.Label(table, bg="snow", text="PHOTO", font="georgia").grid(row=0, column=4)
tk.Label(table, bg="snow", text="SELECT CANDIDATE",
         font="georgia").grid(row=0, column=5)


# Create table rows with data
photo_dict = {}  # create empty dictionary to store PhotoImage objects

for i, row in enumerate(rows):
    text = row[4]
    path = text.decode()
    img = Image.open(path)
    img = img.resize((100, 100))
    photo = ImageTk.PhotoImage(img)  # create PhotoImage object
    photo_dict[i] = photo  # store PhotoImage object in dictionary

    tk.Label(table, bg="snow", text=row[0]).grid(row=i+1, column=0)
    tk.Label(table, bg="snow", text=row[1]).grid(row=i+1, column=1)
    tk.Label(table, bg="snow", text=row[2]).grid(row=i+1, column=2)
    tk.Label(table, wraplength=200, bg="snow",
             text=row[3]).grid(row=i+1, column=3)

    # use the PhotoImage object to create the label
    l2 = tk.Label(table, image=photo)
    l2.grid(row=i+1, column=4)
    tk.Radiobutton(table, bg="pink2", variable=radio, value=row[0], command=sel
                   ).grid(row=i+1, column=5)
    tk.Radiobutton(table, bg="pink2", variable=radio, value=row[0], command=sel
                   ).select()

conn.commit()
voter_window.mainloop()
