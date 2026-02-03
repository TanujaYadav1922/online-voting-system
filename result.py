from tkinter import *
from PIL import ImageTk, Image
import tkinter as tk
import mysql.connector as connector

result_window = Tk()
result_window.state('zoomed')
result_window.resizable(False, False)
result_window.title('Election Result')
result_window.configure(bg='mint cream')

conn = connector.connect(host='localhost', user='root',
                         password='sai@9077', database='login')
c = conn.cursor()
display = c.execute("SELECT * FROM candidate_table")
rows = c.fetchall()


heading = Label(result_window, text='RESULT', font=(
    'Georgia 50 bold'), bg='sky blue', fg='black')
heading.pack()

table = tk.Frame(result_window)
table = Frame(result_window, bg='lightgrey',
              highlightbackground="black", highlightthickness=2)
table.place(x=730, y=200)

tk.Label(table, bg="lightgrey", text="ROLL NO.",
         font="georgia").grid(row=0, column=0)
tk.Label(table, bg="lightgrey", text="NAME",
         font="georgia").grid(row=0, column=1)


tk.Label(table, bg="lightgrey", text="ROLL NO.",
         font="georgia").grid(row=0, column=0)
tk.Label(table, bg="lightgrey", text="NAME",
         font="georgia").grid(row=0, column=1)
tk.Label(table, bg="lightgrey", text="PHOTO",
         font="georgia").grid(row=0, column=2)
tk.Label(table, bg="lightgrey", text="NUMBER OF VOTES",
         font="georgia").grid(row=0, column=3)


photo_dict = {}  # create empty dictionary to store PhotoImage objects

for i, row in enumerate(rows):
    text = row[4]
    path = text.decode()
    img = Image.open(path)
    img = img.resize((100, 100))
    photo = ImageTk.PhotoImage(img)  # create PhotoImage object
    photo_dict[i] = photo  # store PhotoImage object in dictionary

    tk.Label(table, bg="lightgrey", text=row[0]).grid(row=i+1, column=0)
    tk.Label(table, bg="lightgrey", text=row[1]).grid(row=i+1, column=1)
    c.execute("select count(Roll_no) from reg_table where voted = %s",
              [(row[0])])
    resultCount=c.fetchall()
    tk.Label(table, bg="lightgrey", text=resultCount).grid(
        row=i+1, column=3)
    # use the PhotoImage object to create the label
    l2 = tk.Label(table, image=photo)
    l2.grid(row=i+1, column=2)

result_window.mainloop()
